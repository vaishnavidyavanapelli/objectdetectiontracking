
import cv2
import os
import time

video_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "input_video.mp4"
)

cap = cv2.VideoCapture(video_path)

if not cap.isOpened():
    print("Cannot open video")
    exit()

print("Video opened successfully!")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Video finished. Restarting...")
        cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
        continue

    cv2.imshow("VIDEO TEST", frame)

    key = cv2.waitKey(30) & 0xFF

    if key == ord('q'):
        break

    time.sleep(0.01)

cap.release()
cv2.destroyAllWindows()
print("Video test completed!")
