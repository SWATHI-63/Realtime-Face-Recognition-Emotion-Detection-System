# Real-time Face Recognition and Expression Detection System

A comprehensive Python application that combines real-time face detection, recognition, and emotion analysis using OpenCV and DeepFace.

## 🎯 Features

- **Real-time Webcam Capture**: Live video processing with face detection
- **Face Recognition**: Identify known individuals using template matching
- **Emotion Detection**: Analyze 7 different emotions (happy, sad, angry, surprised, neutral, fear, disgust)
- **Multi-face Support**: Detect and process multiple faces simultaneously
- **CSV Logging**: Automatic attendance and mood tracking
- **Live Overlay**: Display names and emotions on video feed
- **Confidence Scoring**: Accuracy indicators for recognition and emotions
- **Screenshot Capture**: Save frames with detections

## 🛠️ Technology Stack

- **OpenCV**: Face detection and video processing
- **DeepFace**: AI-powered emotion recognition
- **TensorFlow**: Deep learning backend
- **NumPy & Pandas**: Data processing and analysis
- **PIL**: Image processing
- **MTCNN**: Advanced face detection

## 📦 Installation

### Prerequisites

- Python 3.8+
- Webcam or USB camera
- Minimum 4GB RAM (8GB+ recommended)

### Install Dependencies

```bash
# Clone or download the project
cd Face_recognition_using_opencv

# Install required packages
pip install opencv-python deepface tensorflow tf-keras mtcnn pillow pandas numpy
```

## 🚀 Quick Start

### 1. Set Up Known Faces

Create a `known_faces` directory and add photos of people you want to recognize:

```
known_faces/
├── Alice.jpg
├── Bob.jpg
├── Charlie.jpg
└── Diana.jpg
```

### 2. Run the System

```bash
# Start the real-time detection system
python real_time_face_recognition.py

# Or run the demo to see capabilities
python demo_system.py

# Set up sample faces for testing
python setup_faces.py
```

### 3. Use the System

- **Start Detection**: The webcam will open automatically
- **Quit**: Press 'q' to exit
- **Save Screenshot**: Press 's' to save current frame
- **View Logs**: Check `attendance_log.csv` for records

## 📊 Output Files

### CSV Log Format

The system creates `attendance_log.csv` with the following structure:

```csv
Name,DateTime,Emotion,Confidence,Status
Alice,2025-09-29 09:30:15,Happy,85.3%,Present
Bob,2025-09-29 09:32:22,Neutral,78.9%,Present
Charlie,2025-09-29 09:35:45,Surprised,92.1%,Present
Unknown,2025-09-29 09:40:33,Sad,73.4%,Unknown
```

## 🎭 Supported Emotions

The system can detect and classify 7 different emotions:

1. **Happy** - Joy, smile, positive expressions
2. **Sad** - Sorrow, frown, negative expressions  
3. **Angry** - Anger, irritation, hostile expressions
4. **Surprised** - Surprise, shock, astonishment
5. **Neutral** - Calm, relaxed, no strong emotion
6. **Fear** - Fear, worry, anxiety
7. **Disgust** - Disgust, dislike, aversion

## 🔧 Configuration

### Face Recognition Settings

- **Confidence Threshold**: Adjust in `recognize_face_simple()` method
- **Face Size**: Minimum detection size can be modified in `detectMultiScale()`
- **Processing Frequency**: Change frame processing interval for performance

### Emotion Detection

- **Models**: Uses pre-trained DeepFace models
- **Threading**: Emotion detection runs in background threads
- **Caching**: Results are cached to improve performance

## 📁 File Structure

```
Face_recognition_using_opencv/
├── real_time_face_recognition.py  # Main application
├── demo_system.py                 # System demonstration
├── setup_faces.py                 # Face setup utility
├── known_faces/                   # Directory for known face images
├── attendance_log.csv             # Generated log file
├── demo_attendance.csv            # Demo log file
└── README.md                      # This file
```

## 🖥️ System Requirements

### Minimum Requirements
- **OS**: Windows 10, macOS 10.14, or Linux Ubuntu 18.04+
- **RAM**: 4GB (8GB+ recommended)
- **CPU**: Multi-core processor
- **Camera**: USB webcam or built-in camera
- **Python**: 3.8 or higher

### Recommended Requirements
- **RAM**: 8GB+
- **CPU**: Intel i5/AMD Ryzen 5 or better
- **GPU**: NVIDIA GPU with CUDA (optional, for faster processing)

## 🎮 Usage Examples

### Basic Usage

```python
from real_time_face_recognition import RealTimeFaceRecognitionSystem

# Initialize system
system = RealTimeFaceRecognitionSystem()

# Run the system
system.run_system()
```

### Custom Configuration

```python
# Adjust face detection parameters
faces = face_cascade.detectMultiScale(
    gray,
    scaleFactor=1.1,      # Image pyramid scaling
    minNeighbors=5,       # Quality vs speed tradeoff
    minSize=(60, 60)      # Minimum face size
)
```

## 🔍 Troubleshooting

### Common Issues

**Camera not detected**
- Check camera permissions
- Verify camera index (try 0, 1, 2)
- Close other applications using the camera

**Emotion detection errors**
- Ensure tf-keras is installed: `pip install tf-keras`
- Check internet connection (downloads models on first run)
- Verify TensorFlow installation

**Face recognition accuracy**
- Add multiple photos per person
- Use clear, well-lit photos
- Ensure faces are front-facing
- Adjust confidence threshold

**Performance issues**
- Reduce frame processing frequency
- Lower camera resolution
- Close unnecessary applications
- Consider using GPU acceleration

## 🔬 Technical Details

### Face Detection Pipeline

1. **Capture Frame**: Get video frame from webcam
2. **Preprocessing**: Convert to grayscale
3. **Face Detection**: Use Haar cascades
4. **Face Extraction**: Extract detected face regions
5. **Recognition**: Match against known faces
6. **Emotion Analysis**: Analyze facial expressions
7. **Display Results**: Overlay information on video
8. **Log Data**: Save to CSV file

### Performance Optimization

- **Threading**: Emotion detection runs in separate threads
- **Frame Skipping**: Process every Nth frame to reduce CPU load
- **Result Caching**: Cache emotion results to avoid recomputation
- **Memory Management**: Efficient image processing and memory usage

## 📈 Future Enhancements

- **Database Integration**: Store data in SQL database
- **Web Interface**: Browser-based control panel
- **Mobile App**: Smartphone companion app
- **Cloud Integration**: Remote monitoring and alerts
- **Advanced Analytics**: Detailed reporting and insights
- **Multiple Camera Support**: Monitor multiple locations

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## 📄 License

This project is open source and available under the MIT License.

## 🆘 Support

For support and questions:
- Check the troubleshooting section
- Review the code comments
- Test with the demo system first
- Ensure all dependencies are installed

## 🏆 Acknowledgments

- **OpenCV**: Computer vision library
- **DeepFace**: Facial analysis library
- **TensorFlow**: Machine learning framework
- **Contributors**: Thanks to all contributors

---

**Created with ❤️ for real-time face recognition and emotion detection**
