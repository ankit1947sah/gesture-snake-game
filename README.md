# Nokia Snake Game - Gesture Control

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue)](https://python.org/)
[![OpenCV](https://img.shields.io/badge/OpenCV-4.x-orange)](https://opencv.org/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-Latest-green)](https://mediapipe.dev/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

**Created by Ankit Kumar**

A classic Nokia Snake game controlled by hand gestures via webcam using MediaPipe and OpenCV. Experience the nostalgia of Nokia Snake with modern AI-powered gesture recognition!

---

## 🎮 Features

### Classic Nokia Snake Game
- **Authentic Nokia-style graphics** with green monochrome theme.
- **Grid-based movement** with rectangular snake segments.
- **Growing snake** mechanics - snake grows when eating fruit.
- **Collision detection** - game ends when hitting walls or self.
- **Score tracking** - earn points by eating fruit.
- **Smooth animations** with particle effects when eating or colliding.

### 👋 Hand Gesture Controls
- **MediaPipe hand tracking** for real-time gesture recognition.
- **Swipe gestures** - move hand (wrist) up/down/left/right to control snake direction.
- **Pinch gesture** - bring thumb and index finger together for speed boost.
- **Face detection** - shows your face in the gesture window.
- **Visual feedback** - see hand landmarks, FPS, and current direction.

---

## 🚀 Quick Start

### 1. Install Dependencies
Run the setup script to automatically install all required packages:
```bash
python setup.py
```
Or install manually:
```bash
pip install -r requirements.txt
```

### 2. Run the Game
```bash
python main.py
```

---

## 📋 Requirements
- **Python 3.10+**
- **Webcam** (built-in or external)
- **Required packages:**
  - opencv-python
  - mediapipe
  - numpy
  - pygame

---

## 🕹 Controls

### Hand Gestures
| Gesture | Action |
| :--- | :--- |
| **Swipe Up** | Move snake up |
| **Swipe Down** | Move snake down |
| **Swipe Left** | Move snake left |
| **Swipe Right** | Move snake right |
| **Pinch** (thumb + index) | Speed boost |
| **Index Up** (Game Over) | Restart game |

### Game Controls
- **ESC** - Quit game
- **R** - Restart game (on Game Over screen)
- **Mouse Click** - Click the "RESTART" button on screen
- **Q** - Quit in the gesture window

---

## 🔧 Technical Details

### Game Engine
- **Pygame** for graphics and window management.
- **Grid-based movement** (20x20 pixel grid cells).
- **60 FPS** visual refresh rate.
- **Variable speed** (8-20 FPS based on boost).

### Computer Vision
- **MediaPipe Tasks API** for robust hand and face detection.
- **Dynamic Lighting Correction** for better visibility in dim rooms.
- **Velocity-based Swipe detection** for sharp, responsive turns.

---

## 🛠 Troubleshooting

### Camera Issues
*Error: Could not open webcam*
- Ensure webcam is connected and not used by other apps (Zoom, Teams, etc.).
- Try changing `CAMERA_INDEX` in `snake_game/config.py` from `0` to `1` or `2`.

### Performance Issues
- **Low FPS**: Close background apps. Ensure you are in a well-lit environment.
- **Gesture lag**: Try adjusting `VELOCITY_THRESHOLD` in `config.py` for sensitivity.

---

## 📜 License
This project is open-source and available under the **MIT License**.

## 👤 Author
**Created by Ankit Kumar** :)
- A passionate developer creating innovative gaming experiences with AI and computer vision.

**Enjoy playing Nokia Snake with hand gestures! 🐍👋**
