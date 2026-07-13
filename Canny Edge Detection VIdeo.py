import numpy as np
import cv2 as cv

cam = cv.VideoCapture(0)

while(1):
    ret,frame = cam.read()
    frame = cv.cvtColor(frame,cv.COLOR_BGR2GRAY)
    edges = cv.Canny(frame,100,200)
    cv.imshow('edges',edges)

    key = cv.waitKey(20)
    if key == 27:
        break

cam.release()
cv.destroyAllWindows()
