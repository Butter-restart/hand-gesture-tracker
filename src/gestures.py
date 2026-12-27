# Index, middle, ring, pinky tips
FINGER_TIPS = [8, 12, 16, 20]


def get_extended_fingers(landmarks):
    return [landmarks[tip].y < landmarks[tip - 2].y for tip in FINGER_TIPS]


def detect_gesture(landmarks):
    extended = get_extended_fingers(landmarks)

    if extended == [False, False, False, False]:
        return "FIST"
    if extended == [True, True, False, False]:
        return "PEACE"
    if extended == [True, True, True, True]:
        return "OPEN PALM"
    return "UNKNOWN"
