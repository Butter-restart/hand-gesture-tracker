import os
import time
import cv2
import mediapipe as mp

# Avoids SIGKILL crash on Arch + MediaPipe 1.4.0
os.environ.setdefault("CPUPROFILE_FREQUENCY", "0")

from src.tracker import create_landmarker, draw_hand
from src.gestures import detect_gesture


def main():
    cap = cv2.VideoCapture(0)
    if not cap.isOpened():
        print("Could not open webcam")
        return

    start = time.monotonic()

    with create_landmarker() as landmarker:
        while cap.isOpened():
            ret, frame = cap.read()
            if not ret:
                break

            frame = cv2.flip(frame, 1)
            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
            ts = int((time.monotonic() - start) * 1000)

            result = landmarker.detect_for_video(mp_image, ts)

            gesture = "NO HAND"
            if result.hand_landmarks:
                lm = result.hand_landmarks[0]
                draw_hand(frame, lm, cv2)
                gesture = detect_gesture(lm)

            cv2.putText(
                frame,
                f"Gesture: {gesture}",
                (20, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.1,
                (0, 255, 0),
                2,
            )
            cv2.imshow("Hand Gesture Tracker", frame)

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
