import cv2

camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Unable to access camera")
    exit()

while True:
    success, frame = camera.read()

    if not success:
        break

    cv2.rectangle(
        frame,
        (100, 100),
        (300, 300),
        (0, 255, 0),
        2
    )

    cv2.imshow("SafeVision AI", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()