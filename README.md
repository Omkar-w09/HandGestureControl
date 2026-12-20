# Hand Gesture Game Controller

A real-time computer vision hand-gesture controller built with **Python, OpenCV, and MediaPipe** that translates webcam hand gestures into keyboard inputs for controlling PC racing games (such as Hill Climb Racing).

---

## Features

- **Real-Time Hand Tracking:** Tracks 21 hand landmarks from a standard webcam using MediaPipe Hands.
- **Direct Keyboard Input:** Maps open-palm and closed-fist gestures to smooth game controls via `pydirectinput` (DirectX-compatible on Windows).
- **Live Visual Overlay:** Displays hand landmarks and current action state (`ACCELERATING`, `BRAKING`, `NEUTRAL`) on the webcam feed.
- **Modular Helper Classes:** Includes reusable `HandTracker` and `GestureController` classes for alternative `up`/`down` arrow key mappings via the `keyboard` library.

---

## Gesture Controls (`main.py`)

| Hand Gesture | On-Screen Status | Keyboard Action | Game Effect |
| :--- | :--- | :--- | :--- |
| **Open Palm** (fingers extended) | `ACCELERATING` | Holds `Right Arrow` | Accelerate / Gas |
| **Closed Fist** (fingers curled) | `BRAKING` | Holds `Left Arrow` | Brake / Reverse |
| **Other / Partial Pose** | `NEUTRAL` | Releases both keys | Coast / Idle |
| **Press `q` key** | — | Releases keys & exits | Quit application |

---

## Project Structure

```text
HandGestureControl/
├── main.py                  # Standalone webcam loop using OpenCV, MediaPipe & PyDirectInput (Left/Right keys)
├── hand_tracker.py          # Reusable MediaPipe HandTracker wrapper class
├── gesture_controller.py    # Alternative GestureController class using keyboard library (Up/Down keys)
├── requirements.txt         # Python dependencies
├── .gitignore               # Python/IDE ignore rules
└── README.md                # Project documentation
```

---

## Tech Stack

- **Language:** Python 3
- **Computer Vision:** OpenCV (`opencv-python`), MediaPipe (`mediapipe`)
- **Input Automation:** `pydirectinput` (Windows DirectInput), `keyboard`

---

## Setup & Installation

### Prerequisites
- Python 3.9 – 3.12 (recommended for MediaPipe compatibility)
- Windows OS (required for `pydirectinput`)
- Working webcam

### Steps to Run Locally

1. **Clone the repository**
   ```bash
   git clone https://github.com/Omkar-w09/HandGestureControl.git
   cd HandGestureControl
   ```

2. **(Optional) Create and activate a virtual environment**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the controller**
   ```bash
   python main.py
   ```
   Open your game window, keep it focused, and show your hand to the webcam. Press **`q`** in the preview window to stop.

---

## Author

**Omkar Wankhade**  
B.Tech in Artificial Intelligence & Data Science
