from collections import deque
from pathlib import Path
import subprocess
import time

import cv2
import mediapipe as mp
import pyautogui


SWIPE_DISTANCE = 0.12
SWIPE_WINDOW_SECONDS = 0.55
COOLDOWN_SECONDS = 0.8

CAMERA_INDEX = 0
WINDOW_NAME = "bookswipe - press ESC to quit"
SOUND_PATH = Path(__file__).with_name("sound.wav")


def get_hand_center_x(hand_landmarks):
    """Return the average x position of all detected hand landmarks."""
    landmarks = hand_landmarks.landmark
    return sum(point.x for point in landmarks) / len(landmarks)


def get_arrow_key(hand_label, delta_x):
    """Map user-perspective hand swipes to arrow keys."""
    if hand_label == "Right" and delta_x <= -SWIPE_DISTANCE:
        return "right"
    if hand_label == "Left" and delta_x >= SWIPE_DISTANCE:
        return "left"
    return None


def draw_status(frame, message):
    cv2.putText(
        frame,
        message,
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (0, 255, 0),
        2,
        cv2.LINE_AA,
    )


def play_turn_sound():
    if not SOUND_PATH.exists():
        return

    subprocess.Popen(
        ["afplay", str(SOUND_PATH)],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )


def main():
    pyautogui.PAUSE = 0

    mp_hands = mp.solutions.hands
    mp_drawing = mp.solutions.drawing_utils

    hand_history = {"Left": deque(), "Right": deque()}
    last_triggered_at = {"Left": 0.0, "Right": 0.0}
    last_message = "Ready"

    cap = cv2.VideoCapture(CAMERA_INDEX)
    if not cap.isOpened():
        raise RuntimeError("카메라를 열 수 없습니다. 카메라 권한과 연결 상태를 확인하세요.")

    with mp_hands.Hands(
        max_num_hands=2,
        min_detection_confidence=0.7,
        min_tracking_confidence=0.7,
    ) as hands:
        while True:
            ok, frame = cap.read()
            if not ok:
                break

            frame = cv2.flip(frame, 1)
            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            rgb_frame.flags.writeable = False
            results = hands.process(rgb_frame)
            rgb_frame.flags.writeable = True

            now = time.time()

            if results.multi_hand_landmarks and results.multi_handedness:
                for hand_landmarks, handedness in zip(
                    results.multi_hand_landmarks,
                    results.multi_handedness,
                ):
                    hand_label = handedness.classification[0].label
                    center_x = get_hand_center_x(hand_landmarks)
                    history = hand_history[hand_label]

                    history.append((now, center_x))
                    while history and now - history[0][0] > SWIPE_WINDOW_SECONDS:
                        history.popleft()

                    if history:
                        delta_x = center_x - history[0][1]
                        arrow_key = get_arrow_key(hand_label, delta_x)
                        can_trigger = now - last_triggered_at[hand_label] >= COOLDOWN_SECONDS

                        if arrow_key and can_trigger:
                            pyautogui.press(arrow_key)
                            play_turn_sound()
                            last_triggered_at[hand_label] = now
                            history.clear()
                            last_message = f"{hand_label} hand swipe -> {arrow_key}"

                    mp_drawing.draw_landmarks(
                        frame,
                        hand_landmarks,
                        mp_hands.HAND_CONNECTIONS,
                    )

            draw_status(frame, last_message)
            cv2.imshow(WINDOW_NAME, frame)

            if cv2.waitKey(1) & 0xFF == 27:
                break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()