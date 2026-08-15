# AI Virtual Mouse 🖱️

An AI-powered Virtual Mouse built using Computer Vision and Hand Gesture Recognition. This project allows users to control mouse movements, clicks, and scrolling using real-time hand gestures through a webcam.

---

## 🚀 Features

- Real-time hand tracking
- Cursor movement using index finger
- Left click gesture
- Scroll up and down
- Smooth mouse movement
- Whole screen coverage
- Pause/Resume mouse control
- Gesture-based interaction

---

## 🛠️ Tech Stack

- Python
- OpenCV
- MediaPipe
- PyAutoGUI
- NumPy

---

## 📂 Project Structure

AI_Virtual_Mouse/
│
├── main.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── assets/
│   └── screenshot.png

---

## ⚙️ Installation

### Clone the repository

git clone <your-repository-link>

### Navigate to project folder

cd AI_Virtual_Mouse

### Install dependencies

pip install opencv-python mediapipe pyautogui numpy

---

## ▶️ Run the Project

python main.py

---

## ✋ Gesture Controls

| Gesture | Action |
|----------|---------|
| Index Finger Movement | Move Cursor |
| Thumb + Index Close | Left Click |
| Index + Middle Close Upward | Scroll Up |
| Index + Middle Close Downward | Scroll Down |
| Index + Pinky Close | Pause/Resume Mouse |

---

## 💡 How It Works

1. Webcam captures live video feed.
2. MediaPipe detects hand landmarks.
3. Finger coordinates are extracted.
4. OpenCV processes the frames.
5. PyAutoGUI performs mouse actions based on gestures.

---

## 📌 Applications

- Touchless computer interaction
- Accessibility systems
- Gesture-controlled interfaces
- AI & Computer Vision projects
- Human-Computer Interaction systems

---

## 📈 Future Improvements

- Right click gesture
- Drag and drop support
- Double click gesture
- Volume/Brightness control
- Virtual keyboard integration
- Custom gesture mapping

---

## 👨‍💻 Author

Anmol Choudhary

