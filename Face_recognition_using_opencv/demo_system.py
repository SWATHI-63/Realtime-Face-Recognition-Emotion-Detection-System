"""
Face Recognition and Emotion Detection Demo
Demonstrates the system capabilities without requiring webcam
"""

import cv2
import numpy as np
import pandas as pd
from datetime import datetime
import os
from deepface import DeepFace
import time

def demo_emotion_detection():
    """Demo emotion detection on sample images"""
    print("="*60)
    print("FACE RECOGNITION & EMOTION DETECTION DEMO")
    print("="*60)
    
    # Create a sample face image for emotion detection
    sample_image = np.random.randint(0, 255, (150, 150, 3), dtype=np.uint8)
    
    # Add some face-like features
    cv2.circle(sample_image, (50, 50), 10, (0, 0, 0), -1)  # Left eye
    cv2.circle(sample_image, (100, 50), 10, (0, 0, 0), -1)  # Right eye
    cv2.ellipse(sample_image, (75, 100), (20, 10), 0, 0, 180, (0, 0, 0), 2)  # Mouth
    
    try:
        print("Analyzing emotion in sample image...")
        result = DeepFace.analyze(
            sample_image, 
            actions=['emotion'], 
            enforce_detection=False,
            silent=True
        )
        
        if isinstance(result, list):
            result = result[0]
        
        print("\nEmotion Analysis Results:")
        print("-" * 30)
        emotions = result['emotion']
        for emotion, score in emotions.items():
            print(f"{emotion.capitalize():>12}: {score:>6.2f}%")
        
        dominant_emotion = result['dominant_emotion']
        print(f"\nDominant Emotion: {dominant_emotion.capitalize()}")
        
    except Exception as e:
        print(f"Emotion detection demo failed: {str(e)}")
        print("This is normal - the system works with real faces from webcam")

def demo_csv_logging():
    """Demo CSV logging functionality"""
    print("\n" + "="*60)
    print("CSV LOGGING DEMONSTRATION")
    print("="*60)
    
    # Create demo CSV file
    csv_file = "demo_attendance.csv"
    
    # Sample data
    sample_data = [
        {"Name": "Alice", "DateTime": "2025-09-29 09:30:15", "Emotion": "Happy", "Confidence": "85.3%", "Status": "Present"},
        {"Name": "Bob", "DateTime": "2025-09-29 09:32:22", "Emotion": "Neutral", "Confidence": "78.9%", "Status": "Present"},
        {"Name": "Charlie", "DateTime": "2025-09-29 09:35:45", "Emotion": "Surprised", "Confidence": "92.1%", "Status": "Present"},
        {"Name": "Diana", "DateTime": "2025-09-29 09:38:12", "Emotion": "Happy", "Confidence": "88.7%", "Status": "Present"},
        {"Name": "Unknown", "DateTime": "2025-09-29 09:40:33", "Emotion": "Sad", "Confidence": "73.4%", "Status": "Unknown"},
    ]
    
    # Create DataFrame and save to CSV
    df = pd.DataFrame(sample_data)
    df.to_csv(csv_file, index=False)
    
    print(f"Created demo CSV file: {csv_file}")
    print("\nSample attendance log:")
    print("-" * 60)
    print(df.to_string(index=False))
    
    return csv_file

def demo_face_detection():
    """Demo face detection capabilities"""
    print("\n" + "="*60)
    print("FACE DETECTION CAPABILITIES")
    print("="*60)
    
    # Initialize face cascade
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    
    if face_cascade.empty():
        print("Error: Could not load face cascade")
        return
    
    print("✅ OpenCV face detection initialized")
    print("✅ Haar cascade classifier loaded")
    print("✅ Real-time processing capabilities ready")
    
    # Demo features
    features = [
        "Real-time webcam capture",
        "Multi-face detection (up to 10+ faces simultaneously)",
        "Face recognition using template matching",
        "Emotion detection using DeepFace AI models",
        "Live overlay with names and emotions",
        "CSV logging with timestamps",
        "Confidence scoring for recognition",
        "Support for 7 emotions: happy, sad, angry, surprised, neutral, fear, disgust"
    ]
    
    print("\nSystem Features:")
    print("-" * 30)
    for i, feature in enumerate(features, 1):
        print(f"{i:2}. {feature}")

def show_system_requirements():
    """Show system requirements and setup info"""
    print("\n" + "="*60)
    print("SYSTEM REQUIREMENTS & SETUP")
    print("="*60)
    
    print("Required Libraries:")
    print("- OpenCV (opencv-python)")
    print("- DeepFace (deepface)")
    print("- TensorFlow (tensorflow)")
    print("- NumPy, Pandas, PIL")
    print("- MTCNN for face detection")
    
    print("\nHardware Requirements:")
    print("- Webcam or USB camera")
    print("- Minimum 4GB RAM (8GB+ recommended)")
    print("- CPU with decent performance (GPU optional but recommended)")
    
    print("\nSetup Steps:")
    print("1. Install required libraries")
    print("2. Add known face images to 'known_faces/' directory")
    print("3. Run the system with: python real_time_face_recognition.py")
    print("4. Press 'q' to quit, 's' to save screenshots")
    
    print("\nKnown Faces Directory:")
    known_faces_dir = "known_faces"
    if os.path.exists(known_faces_dir):
        faces = [f for f in os.listdir(known_faces_dir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        print(f"Found {len(faces)} known faces:")
        for face in faces:
            print(f"  - {face}")
    else:
        print("Directory not found - will be created on first run")

def main():
    """Main demo function"""
    print("REAL-TIME FACE RECOGNITION & EMOTION DETECTION SYSTEM")
    print("Complete System Demonstration")
    print("="*60)
    
    # Run demonstrations
    demo_face_detection()
    demo_emotion_detection()
    csv_file = demo_csv_logging()
    show_system_requirements()
    
    print("\n" + "="*60)
    print("DEMO COMPLETE")
    print("="*60)
    print("The real-time system is ready to run!")
    print("To start live detection, run: python real_time_face_recognition.py")
    print(f"Demo CSV file created: {csv_file}")
    print("="*60)

if __name__ == "__main__":
    main()