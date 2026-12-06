import cv2, mediapipe as mp, pyautogui

cap = cam = cv2.VideoCapture(0)
hand_detector = mp.solutions.hands.Hands()
drawing_utils = mp.solutions.drawing_utils
screen_w, screen_h = pyautogui.size()

index_y= 0 

while True:
    _, frame = cap.read()
    frame = cv2.flip(frame, 1)
    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    output = hand_detector.process(rgb_frame)
    hands = output.multi_hand_landmarks
    if hands:
        for hand in hands:
            drawing_utils.draw_landmarks(frame, hand)
            landmarks = hand.landmark
            for id, landmark in enumerate(landmarks):
                x = int(landmark.x * frame.shape[1])
                y = int(landmark.y * frame.shape[0])
                if (id == 8):
                    cv2.circle(img=frame,center=(x,y), radius=10, color=(0, 144, 0), thickness=3)
                    pyautogui.moveTo((screen_w)/ frame.shape[1] * x, screen_h / frame.shape[0] * y)
                    index_y = screen_h / frame.shape[0] * y
                if (id == 4):
                    cv2.circle(img=frame,center=(x,y), radius=10, color=(0, 144, 0), thickness=3)
                    thumb_y = screen_h / frame.shape[0] * y
                    if abs(index_y - thumb_y) < 20:
                        pyautogui.click()
                        pyautogui.sleep(1)


    cv2.imshow("Virtual Mouse", frame)
    cv2.waitKey(1)
