import cv2
def pencil_sketch(image):
    gray=cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    inverted=255-gray
    blurred = cv2.GaussianBlur(inverted, (21, 21), sigmaX=0, sigmaY=0)
    inverted_blur = 255 - blurred
    sketch = cv2.divide(gray, inverted_blur, scale=256.0)
    return sketch
cap=cv2.VideoCapture(0)
while True:
    ret, frame = cap.read()
    if not ret:
        break
    sketch_frame = pencil_sketch(frame)
    # Show the sketch frame
    cv2.imshow("Live Pencil Sketch", sketch_frame)
    # Press 'q' to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()