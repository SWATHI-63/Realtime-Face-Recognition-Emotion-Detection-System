"""
Real-time Face Recognition and Expression Detection System
Using OpenCV for face detection and DeepFace for emotion recognition
Features:
- Live webcam capture
- Face detection and recognition
- Emotion analysis (happy, sad, angry, neutral, surprise, fear, disgust)
- CSV logging for attendance and mood tracking
- Real-time display of names and emotions
"""

import cv2
import numpy as np
import pandas as pd
from datetime import datetime
import os
import pickle
from deepface import DeepFace
import threading
import queue
import time

class RealTimeFaceRecognitionSystem:
    def __init__(self):
        # Initialize face detection
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        
        # Known faces database
        self.known_face_encodings = []
        self.known_face_names = []
        self.known_faces_dir = "known_faces"
        
        # CSV logging
        self.csv_file = "attendance_log.csv"
        self.init_csv()
        
        # Emotion detection queue for threading
        self.emotion_queue = queue.Queue()
        self.emotion_results = {}
        
        # Create known faces directory
        if not os.path.exists(self.known_faces_dir):
            os.makedirs(self.known_faces_dir)
            print(f"Created directory: {self.known_faces_dir}")
            print("Please add images of known people to this directory")
        
        # Load known faces
        self.load_known_faces()
        
        print("Real-time Face Recognition System Initialized!")
        print(f"Known faces loaded: {len(self.known_face_names)}")
        
    def init_csv(self):
        """Initialize CSV file for logging"""
        if not os.path.exists(self.csv_file):
            df = pd.DataFrame(columns=['Name', 'DateTime', 'Emotion', 'Confidence', 'Status'])
            df.to_csv(self.csv_file, index=False)
            print(f"Created CSV log file: {self.csv_file}")
    
    def load_known_faces(self):
        """Load and encode known faces from the known_faces directory"""
        print("Loading known faces...")
        
        for filename in os.listdir(self.known_faces_dir):
            if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
                name = os.path.splitext(filename)[0]
                image_path = os.path.join(self.known_faces_dir, filename)
                
                try:
                    # Load image
                    image = cv2.imread(image_path)
                    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
                    
                    # Use a simple approach - store the image for template matching
                    # Since face-recognition library requires dlib, we'll use a simpler approach
                    face_image = cv2.resize(rgb_image, (150, 150))
                    
                    self.known_face_encodings.append(face_image)
                    self.known_face_names.append(name)
                    
                    print(f"Loaded face: {name}")
                    
                except Exception as e:
                    print(f"Error loading {filename}: {str(e)}")
    
    def recognize_face_simple(self, face_image):
        """Simple face recognition using template matching"""
        if not self.known_face_encodings:
            return "Unknown", 0.0
        
        face_resized = cv2.resize(face_image, (150, 150))
        best_match_score = float('inf')
        best_match_name = "Unknown"
        
        for i, known_face in enumerate(self.known_face_encodings):
            # Calculate difference between faces
            diff = cv2.absdiff(face_resized, known_face)
            score = np.mean(diff)
            
            if score < best_match_score:
                best_match_score = score
                best_match_name = self.known_face_names[i]
        
        # Threshold for recognition (adjust as needed)
        confidence = max(0, 100 - (best_match_score / 2.55))
        
        if confidence > 60:  # Minimum confidence threshold
            return best_match_name, confidence
        else:
            return "Unknown", confidence
    
    def detect_emotion_async(self, face_image, face_id):
        """Detect emotion using DeepFace in a separate thread"""
        try:
            # DeepFace expects RGB image
            rgb_face = cv2.cvtColor(face_image, cv2.COLOR_BGR2RGB)
            
            # Analyze emotions
            result = DeepFace.analyze(
                rgb_face, 
                actions=['emotion'], 
                enforce_detection=False,
                silent=True
            )
            
            if isinstance(result, list):
                result = result[0]
            
            dominant_emotion = result['dominant_emotion']
            emotion_scores = result['emotion']
            confidence = emotion_scores[dominant_emotion]
            
            self.emotion_queue.put((face_id, dominant_emotion, confidence))
            
        except Exception as e:
            print(f"Emotion detection error: {str(e)}")
            self.emotion_queue.put((face_id, "neutral", 50.0))
    
    def log_to_csv(self, name, emotion, confidence):
        """Log recognition and emotion to CSV"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        status = "Present"
        
        new_entry = pd.DataFrame([{
            'Name': name,
            'DateTime': timestamp,
            'Emotion': emotion,
            'Confidence': f"{confidence:.1f}%",
            'Status': status
        }])
        
        new_entry.to_csv(self.csv_file, mode='a', header=False, index=False)
        print(f"Logged: {name} - {emotion} ({confidence:.1f}%) at {timestamp}")
    
    def process_frame(self, frame):
        """Process a single frame for face detection and recognition"""
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.face_cascade.detectMultiScale(
            gray,
            scaleFactor=1.1,
            minNeighbors=5,
            minSize=(60, 60)
        )
        
        # Process emotion detection results from queue
        while not self.emotion_queue.empty():
            try:
                face_id, emotion, confidence = self.emotion_queue.get_nowait()
                self.emotion_results[face_id] = (emotion, confidence)
            except queue.Empty:
                break
        
        for i, (x, y, w, h) in enumerate(faces):
            face_id = f"face_{i}"
            
            # Extract face region
            face_image = frame[y:y+h, x:x+w]
            
            # Recognize face
            name, face_confidence = self.recognize_face_simple(face_image)
            
            # Get emotion (use cached result or default)
            if face_id in self.emotion_results:
                emotion, emotion_confidence = self.emotion_results[face_id]
            else:
                emotion, emotion_confidence = "analyzing...", 0.0
                # Start emotion detection in background thread
                if len(face_image) > 0:
                    thread = threading.Thread(
                        target=self.detect_emotion_async, 
                        args=(face_image, face_id)
                    )
                    thread.daemon = True
                    thread.start()
            
            # Draw rectangle around face
            color = (0, 255, 0) if name != "Unknown" else (0, 0, 255)
            cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
            
            # Prepare labels
            if name != "Unknown":
                label = f"{name}"
                confidence_label = f"ID: {face_confidence:.1f}%"
            else:
                label = "Unknown Person"
                confidence_label = ""
            
            emotion_label = f"{emotion.title()}: {emotion_confidence:.1f}%"
            
            # Draw labels
            y_offset = y - 10
            cv2.putText(frame, label, (x, y_offset), cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)
            
            if confidence_label:
                cv2.putText(frame, confidence_label, (x, y_offset - 25), cv2.FONT_HERSHEY_SIMPLEX, 0.5, color, 1)
            
            cv2.putText(frame, emotion_label, (x, y + h + 20), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
            
            # Log to CSV (every 30 frames to avoid spam)
            if hasattr(self, 'frame_count'):
                if self.frame_count % 30 == 0 and emotion != "analyzing...":
                    self.log_to_csv(name, emotion, emotion_confidence)
            
        return frame, len(faces)
    
    def run_system(self):
        """Main system loop"""
        print("\n" + "="*60)
        print("REAL-TIME FACE RECOGNITION & EMOTION DETECTION SYSTEM")
        print("="*60)
        print("Features:")
        print("• Live face detection and recognition")
        print("• Real-time emotion analysis")
        print("• CSV logging for attendance tracking")
        print("• Support for multiple faces simultaneously")
        print("="*60)
        print("Press 'q' to quit, 's' to save current frame")
        print("="*60)
        
        # Initialize camera
        cap = cv2.VideoCapture(0)
        
        if not cap.isOpened():
            print("Error: Could not open camera")
            return
        
        # Set camera properties
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, 800)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 600)
        cap.set(cv2.CAP_PROP_FPS, 30)
        
        self.frame_count = 0
        face_detection_count = 0
        
        try:
            while True:
                ret, frame = cap.read()
                
                if not ret:
                    print("Error: Failed to capture frame")
                    break
                
                # Process frame
                processed_frame, num_faces = self.process_frame(frame)
                
                if num_faces > 0:
                    face_detection_count += num_faces
                
                # Add system info to frame
                info_text = f"Frame: {self.frame_count} | Faces: {num_faces} | Total Detections: {face_detection_count}"
                cv2.putText(processed_frame, info_text, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 1)
                
                instruction_text = "Press 'q' to quit, 's' to save frame"
                cv2.putText(processed_frame, instruction_text, (10, processed_frame.shape[0] - 10), 
                           cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)
                
                # Display frame
                cv2.imshow('Real-time Face Recognition & Emotion Detection', processed_frame)
                
                # Handle key presses
                key = cv2.waitKey(1) & 0xFF
                if key == ord('q'):
                    break
                elif key == ord('s'):
                    filename = f"screenshot_{datetime.now().strftime('%Y%m%d_%H%M%S')}.jpg"
                    cv2.imwrite(filename, processed_frame)
                    print(f"Screenshot saved: {filename}")
                
                self.frame_count += 1
                
        except KeyboardInterrupt:
            print("\nSystem stopped by user")
            
        finally:
            cap.release()
            cv2.destroyAllWindows()
            
            print("\n" + "="*60)
            print("SESSION SUMMARY")
            print("="*60)
            print(f"Total frames processed: {self.frame_count}")
            print(f"Total face detections: {face_detection_count}")
            print(f"Known faces in database: {len(self.known_face_names)}")
            print(f"Log file: {self.csv_file}")
            print("="*60)

def main():
    """Main function to run the system"""
    try:
        # Create system instance
        system = RealTimeFaceRecognitionSystem()
        
        # Check if known faces are loaded
        if len(system.known_face_names) == 0:
            print("\n" + "!"*60)
            print("WARNING: No known faces found!")
            print("To add known faces:")
            print(f"1. Add photos to the '{system.known_faces_dir}' directory")
            print("2. Name files as 'PersonName.jpg' (e.g., 'John.jpg', 'Alice.jpg')")
            print("3. Restart the system")
            print("!"*60)
            
            response = input("\nContinue with unknown face detection only? (y/n): ")
            if response.lower() != 'y':
                return
        
        # Run the system
        system.run_system()
        
    except Exception as e:
        print(f"System error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()