# EmotionSense – Facial Expression Recognition

EmotionSense is a deep learning-based project that detects and classifies human emotions from facial expressions in real-time.  
It uses OpenCV and TensorFlow for image processing and emotion classification.

## Features
- Detect faces in images or webcam feed
- Recognize emotions such as Happy, Sad, Angry, Neutral, etc.
- Pre-trained deep learning models for accuracy
- Easy to extend with new datasets

## Installation
```bash
git clone <your-repo-url>
cd emotion_sense
pip install -r requirements.txt
```

## Usage
Run the main application:
```bash
python emotion_app.py
```

Run demo on sample data:
```bash
python demo.py
```

## Project Structure
- `emotion_app.py` → Main script to run detection
- `utils_emotion.py` → Helper functions for preprocessing & detection
- `evaluation.py` → Model evaluation metrics
- `settings.py` → Configuration file
- `models/` → Pre-trained models
- `sample_data/` → Example test images

## License
This project is created for educational purposes and free to modify.
