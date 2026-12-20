import cv2
import mediapipe as mp
import pydirectinput
import numpy as np
import time

mp_hands = mp.solutions.hands
mp_drawing = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.6
)

cap = cv2.VideoCapture(0)

# To avoid holding keys too fast
last_action = None

def is_fist(landmarks):
    tips = [8, 12, 16, 20]
    for tip in tips:
        if landmarks[tip].y < landmarks[tip - 2].y:  
            return False
    return True

def is_open_palm(landmarks):
    tips = [8, 12, 16, 20]
    for tip in tips:
        if landmarks[tip].y > landmarks[tip - 2].y:
            return False
    return True

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    status_text = ""

    if result.multi_hand_landmarks:
        hand_landmarks = result.multi_hand_landmarks[0]
        lm = hand_landmarks.landmark

        # Check hand gestures
        if is_open_palm(lm):
            status_text = "ACCELERATING"

            if last_action != "accelerate":
                pydirectinput.keyUp("left")
                pydirectinput.keyDown("right")
                last_action = "accelerate"

        elif is_fist(lm):
            status_text = "BRAKING"

            if last_action != "brake":
                pydirectinput.keyUp("right")
                pydirectinput.keyDown("left")
                last_action = "brake"

        else:
            status_text = "NEUTRAL"
            pydirectinput.keyUp("right")
            pydirectinput.keyUp("left")
            last_action = None

        # Draw hand landmarks
        mp_drawing.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    cv2.putText(frame, status_text, (50, 50), cv2.FONT_HERSHEY_SIMPLEX,
                1, (0, 255, 0), 3)

    cv2.imshow("Hand Gesture Control", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

pydirectinput.keyUp("right")
pydirectinput.keyUp("left")
cap.release()
cv2.destroyAllWindows()
