import time
import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision

# Tip landmark IDs for Index, Middle, Ring, Pinky
FINGER_TIPS = [8, 12, 16, 20]

# Hand skeleton connections for drawing
HAND_CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (17, 18), (18, 19), (19, 20),
    (0, 17),
]


def count_extended_fingers(landmarks):
    extended = []
    for tip_id in FINGER_TIPS:
        is_open = landmarks[tip_id].y < landmarks[tip_id - 2].y
        extended.append(is_open)
    return extended


def classify_gesture(extended):
    if extended == [False, False, False, False]:
        return "FIST"
    if extended == [True, True, False, False]:
        return "PEACE"
    if extended == [True, True, True, True]:
        return "OPEN PALM"
    return "UNKNOWN"


def draw_hand(frame, landmarks):
    h, w, _ = frame.shape
    points = [(int(lm.x * w), int(lm.y * h)) for lm in landmarks]

    for start_idx, end_idx in HAND_CONNECTIONS:
        cv2.line(frame, points[start_idx], points[end_idx], (0, 255, 255), 2)

    for px, py in points:
        cv2.circle(frame, (px, py), 4, (0, 0, 255), -1)


base_options = python.BaseOptions(model_asset_path="hand_landmarker.task")
options = vision.HandLandmarkerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.VIDEO,
    num_hands=1,
    min_hand_detection_confidence=0.7,
    min_tracking_confidence=0.7,
)

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)
start_time = time.monotonic()

with vision.HandLandmarker.create_from_options(options) as landmarker:
    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        frame = cv2.flip(frame, 1)
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb)
        timestamp_ms = int((time.monotonic() - start_time) * 1000)

        result = landmarker.detect_for_video(mp_image, timestamp_ms)

        gesture = "NO HAND"
        if result.hand_landmarks:
            hand_landmarks = result.hand_landmarks[0]
            draw_hand(frame, hand_landmarks)
            extended = count_extended_fingers(hand_landmarks)
            gesture = classify_gesture(extended)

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
