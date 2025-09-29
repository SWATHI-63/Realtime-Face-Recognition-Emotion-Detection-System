"""
Setup Script for Real-time Face Recognition System
This script helps set up sample faces and demonstrates the system
"""

import cv2
import os
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def create_sample_faces():
    """Create sample face images for testing"""
    known_faces_dir = "known_faces"
    
    if not os.path.exists(known_faces_dir):
        os.makedirs(known_faces_dir)
    
    # Sample names
    sample_names = ["Alice", "Bob", "Charlie", "Diana", "Eve"]
    
    print("Creating sample face images...")
    
    for i, name in enumerate(sample_names):
        # Create a simple colored rectangle as a sample face
        # In real usage, replace these with actual photos
        width, height = 150, 150
        
        # Create different colored backgrounds for each person
        colors = [(255, 200, 200), (200, 255, 200), (200, 200, 255), 
                 (255, 255, 200), (255, 200, 255)]
        
        img = Image.new('RGB', (width, height), colors[i])
        draw = ImageDraw.Draw(img)
        
        # Try to use a font, fallback to default if not available
        try:
            font = ImageFont.truetype("arial.ttf", 20)
        except:
            font = ImageFont.load_default()
        
        # Draw name on image
        text_bbox = draw.textbbox((0, 0), name, font=font)
        text_width = text_bbox[2] - text_bbox[0]
        text_height = text_bbox[3] - text_bbox[1]
        
        text_x = (width - text_width) // 2
        text_y = (height - text_height) // 2
        
        draw.text((text_x, text_y), name, fill=(0, 0, 0), font=font)
        
        # Add a simple face-like pattern
        # Eyes
        draw.ellipse([40, 40, 50, 50], fill=(0, 0, 0))
        draw.ellipse([100, 40, 110, 50], fill=(0, 0, 0))
        
        # Nose
        draw.line([75, 60, 75, 80], fill=(0, 0, 0), width=2)
        
        # Mouth
        draw.arc([60, 90, 90, 110], start=0, end=180, fill=(0, 0, 0), width=2)
        
        # Save image
        filename = os.path.join(known_faces_dir, f"{name}.jpg")
        img.save(filename)
        print(f"Created sample face: {filename}")
    
    print(f"\nSample faces created in '{known_faces_dir}' directory")
    print("Note: Replace these with actual photos for real face recognition!")

def capture_face_from_webcam():
    """Capture faces from webcam for training"""
    print("Face Capture Mode")
    print("Press 's' to save face, 'q' to quit")
    
    cap = cv2.VideoCapture(0)
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    
    known_faces_dir = "known_faces"
    if not os.path.exists(known_faces_dir):
        os.makedirs(known_faces_dir)
    
    name = input("Enter person's name: ").strip()
    if not name:
        print("No name provided, exiting...")
        return
    
    capture_count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 5)
        
        for (x, y, w, h) in faces:
            cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
            cv2.putText(frame, f"Press 's' to save {name}'s face", 
                       (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        cv2.putText(frame, "Press 's' to save, 'q' to quit", 
                   (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.imshow('Face Capture', frame)
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('q'):
            break
        elif key == ord('s') and len(faces) > 0:
            # Save the first detected face
            x, y, w, h = faces[0]
            face_img = frame[y:y+h, x:x+w]
            
            filename = os.path.join(known_faces_dir, f"{name}_{capture_count}.jpg")
            cv2.imwrite(filename, face_img)
            print(f"Saved: {filename}")
            capture_count += 1
    
    cap.release()
    cv2.destroyAllWindows()

def main():
    """Main setup function"""
    print("="*60)
    print("REAL-TIME FACE RECOGNITION SYSTEM SETUP")
    print("="*60)
    print("Choose an option:")
    print("1. Create sample face images (for testing)")
    print("2. Capture faces from webcam")
    print("3. Exit")
    print("="*60)
    
    choice = input("Enter your choice (1-3): ").strip()
    
    if choice == '1':
        create_sample_faces()
        print("\nSample faces created! You can now run the main system.")
        
    elif choice == '2':
        capture_face_from_webcam()
        print("\nFace capture complete! You can now run the main system.")
        
    elif choice == '3':
        print("Goodbye!")
        
    else:
        print("Invalid choice!")

if __name__ == "__main__":
    main()