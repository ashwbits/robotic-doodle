import cv2
import numpy as np
import dlib

# Initialize dlib's face detector and facial landmark predictor
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor('shape_predictor.dat')

# Mouth landmark range (48–67 inclusive)
(mStart, mEnd) = (48, 68)

smile_constant = 5
counter = 0
selfie_number = 0


# Convert dlib rectangle to OpenCV bounding box
def rect_to_bb(rect):
    x = rect.left()
    y = rect.top()
    w = rect.right() - x
    h = rect.bottom() - y
    return (x, y, w, h)


# Convert facial landmarks to NumPy array
def shape_to_np(shape, dtype="int"):
    coords = np.zeros((68, 2), dtype=dtype)

    for i in range(68):
        coords[i] = (shape.part(i).x, shape.part(i).y)

    return coords


# Smile parameter calculation (NumPy 2.0 compatible)
def smile(shape):
    left = shape[48]
    right = shape[54]

    # Average of central mouth points
    mid = (shape[51] + shape[62] + shape[66] + shape[57]) / 4

    v1 = right - left
    v2 = left - mid

    # Manual 2D cross product
    cross_val = v1[0] * v2[1] - v1[1] * v2[0]

    norm = np.linalg.norm(v1)
    if norm == 0:
        return 0

    dist = abs(cross_val) / norm
    return dist


# Start live video capture
cam = cv2.VideoCapture(0)

while cam.isOpened():

    ret, image = cam.read()
    if not ret:
        break

    image = cv2.flip(image, 1)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    rects = detector(gray, 1)

    for i in range(len(rects)):

        (x, y, w, h) = rect_to_bb(rects[i])
        cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)

        cv2.putText(image, f"Face #{i + 1}",
                    (x - 10, y - 10),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.5, (0, 255, 0), 2)

        shape = predictor(gray, rects[i])
        shape = shape_to_np(shape)

        mouth = shape[mStart:mEnd]

        # Draw mouth landmarks
        for (mx, my) in mouth:
            cv2.circle(image, (mx, my), 2, (255, 255, 255), -1)

        # Compute smile parameter
        smile_para = smile(shape)

        cv2.putText(image,
                    f"SP: {smile_para:.2f}",
                    (100, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7, (255, 0, 255), 2)

        if smile_para > smile_constant:
            cv2.putText(image,
                        "Smile Detected",
                        (100, 100),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.7, (0, 255, 0), 2)

            counter += 1

            # Capture selfie if smile sustained for 15 frames
            if counter >= 15:
                selfie_number += 1
                img_name = f"smart_selfie_{selfie_number}.png"
                cv2.imwrite(img_name, image)
                print(f"{img_name} taken!")
                counter = 0
        else:
            counter = 0

    cv2.imshow("live_face", image)

    if cv2.waitKey(1) == 27:
        break

cam.release()
cv2.destroyAllWindows()


    
