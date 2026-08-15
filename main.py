import cv2
import mediapipe as mp
import pyautogui
import numpy as np
import math
import time

# Disable failsafe
pyautogui.FAILSAFE = False

# Webcam size
wCam, hCam = 640, 480

# Frame reduction
frameR = 100

# Smoothening
smoothening = 10

# Mouse control ON/OFF
mouse_enabled = True

# Webcam setup
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
cap.set(3, wCam)
cap.set(4, hCam)

# Screen size
screen_w, screen_h = pyautogui.size()

# MediaPipe setup
mpHands = mp.solutions.hands

hands = mpHands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

mpDraw = mp.solutions.drawing_utils

# Previous mouse location
prev_x, prev_y = 0, 0
curr_x, curr_y = 0, 0

# Click cooldown
last_click = 0

# Pause cooldown
last_pause = 0

while True:

    success, img = cap.read()

    if not success:
        break

    # Flip image
    img = cv2.flip(img, 1)

    # Convert BGR to RGB
    imgRGB = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Hand detection
    results = hands.process(imgRGB)

    landmark_list = []

    if results.multi_hand_landmarks:

        for handLms in results.multi_hand_landmarks:

            # Draw hand landmarks
            mpDraw.draw_landmarks(
                img,
                handLms,
                mpHands.HAND_CONNECTIONS
            )

            # Get landmark coordinates
            for id, lm in enumerate(handLms.landmark):

                h, w, c = img.shape

                cx, cy = int(lm.x * w), int(lm.y * h)

                landmark_list.append((id, cx, cy))

        if landmark_list:

            # Fingertip coordinates
            x1, y1 = landmark_list[8][1:]    # Index
            x2, y2 = landmark_list[4][1:]    # Thumb
            x3, y3 = landmark_list[12][1:]   # Middle
            x4, y4 = landmark_list[20][1:]   # Pinky

            # Draw movement area
            cv2.rectangle(
                img,
                (frameR, frameR),
                (wCam - frameR, hCam - frameR),
                (255, 0, 255),
                2
            )

            # Convert webcam coordinates to screen coordinates
            screen_x = np.interp(
                x1,
                (frameR, wCam - frameR),
                (0, screen_w)
            )

            screen_y = np.interp(
                y1,
                (frameR, hCam - frameR),
                (0, screen_h)
            )

            # Smooth movement
            curr_x = prev_x + (screen_x - prev_x) / smoothening
            curr_y = prev_y + (screen_y - prev_y) / smoothening

            # Move mouse only if enabled
            if mouse_enabled:
                pyautogui.moveTo(curr_x, curr_y)

            prev_x, prev_y = curr_x, curr_y

            # Draw index finger
            cv2.circle(img, (x1, y1), 10, (255, 0, 255), cv2.FILLED)

            # -----------------------------------
            # LEFT CLICK
            # Thumb + Index
            # -----------------------------------

            click_distance = math.hypot(x2 - x1, y2 - y1)

            if click_distance < 30:

                current_time = time.time()

                if current_time - last_click > 0.8:

                    if mouse_enabled:
                        pyautogui.click()

                    last_click = current_time

                    cv2.putText(
                        img,
                        "LEFT CLICK",
                        (20, 50),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        1,
                        (0, 255, 0),
                        3
                    )

            # -----------------------------------
            # SCROLLING
            # Index + Middle
            # -----------------------------------

            scroll_distance = math.hypot(x3 - x1, y3 - y1)

            if scroll_distance < 35:

                if mouse_enabled:

                    # Scroll Up
                    if y3 < y1:

                        pyautogui.scroll(40)

                        cv2.putText(
                            img,
                            "SCROLL UP",
                            (20, 100),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,
                            (255, 255, 0),
                            3
                        )

                    # Scroll Down
                    else:

                        pyautogui.scroll(-40)

                        cv2.putText(
                            img,
                            "SCROLL DOWN",
                            (20, 100),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            1,
                            (255, 255, 0),
                            3
                        )

            # -----------------------------------
            # PAUSE / RESUME MOUSE
            # Index + Pinky
            # -----------------------------------

            pause_distance = math.hypot(x4 - x1, y4 - y1)

            current_time = time.time()

            if pause_distance < 40:

                if current_time - last_pause > 1.5:

                    mouse_enabled = not mouse_enabled

                    last_pause = current_time

            # Status text
            if mouse_enabled:

                cv2.putText(
                    img,
                    "MOUSE ACTIVE",
                    (20, 150),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 255, 0),
                    3
                )

            else:

                cv2.putText(
                    img,
                    "MOUSE PAUSED",
                    (20, 150),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0, 0, 255),
                    3
                )

    # Show output
    cv2.imshow("AI Virtual Mouse", img)

    # Exit using ESC
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()