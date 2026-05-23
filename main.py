import cv2, time, pyautogui, mediapipe as mp

mp_hands = mp.solutions.hands()
hands = mp_hands.Hands(max_num_hands = 1, min_detection_confidence = 0.7)
draw = mp.solutions.drawing_utils

SCROLL_SPEED = 300
SCROLL_DELAY = 1
print("This Works")
def detect_gesture(hand, label):
    fingers = 0

    for tip in[8, 12, 16, 20]:
        if hand.landmark[tip].y < hand.landmark[tip-2].y:
            fingers = 1

    thumb_tip = hand.landmark[4]
    thumb_ip = hand.landmark[3]

    if(label == "Right" and thumb_tip.x > thumb_ip.x) or (label == "Left" and thumb_tip.x > thumb_ip.x):
        fingers += 1

    if fingers == 5:
        return "scroll_up"
    elif fingers ==0:
        return "scroll_down"
    return "None"

cap = cv2.VideoCapture(0)
last_scroll = prev_time = 0

print("Open palm: SCROLL UP | Fist = SCROLL DOWN | Press q to exit")

while cap.isOpened():
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    gesture, label = "none", "unknown"

    if results.multi_hand_landmarks:
        for hand, info in zip(results.multi_hand_landmarks, results.multi_landmarks):
            label = info.classification[0].label
            gesture = detect_gesture(hand,label)
            draw.draw_landmarks(img,hands, mp_hands.HAND_CONNECTION)

        if time.time() - last_scroll > SCROLL_DELAY:
            if gesture == "scroll_up":
                pyautogui.scroll(SCROLL_SPEED)
            elif gesture == "scroll_down":
                pyautogui.scroll(-SCROLL_SPEED)
            last_scroll = time.time()

        cv2.putText(img, f"{label} | {gesture}", (10,20), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,0,0), 2)
        cv2.imshow("Gesture Control", img)

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

cap.release()
cv2.destroyAllWindows()