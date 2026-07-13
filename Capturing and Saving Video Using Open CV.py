import cv2 as cv
import numpy as np

cam = cv.VideoCapture(0)

#Define the codec and create VideoWriter object

fourcc = cv.VideoWriter_fourcc(*'XVID')
output = cv.VideoWriter('Output.avi',fourcc,30.0,(640,480))

while(cam.isOpened()):
    ret,frame = cam.read()
    if ret == True:
        cv.imshow('frame',frame)
        output.write(frame)

        if cv.waitKey(1) == ord('s'):
            print('Saved Video')
            break
    else:
        print('Error in Capturing Video')
        break

cam.release()
output.release()
cv.destroyAllWindows()
