
import cv2

# Open webcam using Windows DirectShow
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

# Try another camera if the first one fails
if not cap.isOpened():
    print("Trying camera 1...")
    cap.release()
    cap = cv2.VideoCapture(1, cv2.CAP_DSHOW)

if not cap.isOpened():
    print("ERROR: Webcam not detected!")
    exit()

print("Webcam started successfully!")
print("Press Q to quit.")

while True:
    ret, frame = cap.read()

    if not ret:
        print("Cannot read webcam frame.")
        break

    cv2.imshow("Webcam Test", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

print("Webcam test completed.")
