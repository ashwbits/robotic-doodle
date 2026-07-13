import numpy as np
import cv2 as cv
##from mathplotlib import pyplot as plt

cam = cv.VideoCapture(0)
lower_yellow = np.array([0,125,125])
upper_yellow = np.array([10,255,255])

while (True):
  ret,frame = cam.read()
  frame = cv.flip(frame,1)

  #Smoothen the image
  image_smooth = cv.GaussianBlur(frame,(7,7),0)
  #Threshold the image for Yellow color
  image_hsv = cv.cvtColor(image_smooth,cv.COLOR_BGR2HSV)
  image_threshold = cv.inRange(image_hsv,lower_yellow,upper_yellow)
  #Find COntours
  contours,heirarchy = cv.findContours(image_threshold,cv.RETR_TREE,cv.CHAIN_APPROX_NONE)
  # fIND the index of the largest contour
  if(len(contours)!=0):
      areas = [cv.contourArea(c) for c in contours]
      max_area = np.argmax(areas)
      cnt = contours[max_area]  
      #Draw bounding rectangle
      x,y,w,h = cv.boundingRect(cnt)
      cv.rectangle(frame,(x,y),(x+w,y+h),(255,0,0),2)
  cv.imshow('Frame',frame)
  key = cv.waitKey(10)
  if key == 27:
    break

cam.release()
cv.destroyAllWindows()
