import cv2 as cv
import numpy as np

img = cv.imread('pic1.png')
img_gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
ret,thresh = cv.threshold(img_gray,127,255,0)
contours,hierarchy = cv.findContours(thresh,cv.RETR_TREE, cv.CHAIN_APPROX_SIMPLE)
cnt = contours[6]
image = cv.drawContours(img,[cnt],0,(0,255,0),3)

M = cv.moments(cnt)
cx = int(M['m10']/M['m00'])
cy = int(M['m01']/M['m00'])
print('Centroid of the contour is',(cx,cy))

area = cv.contourArea(cnt)
print('Area of the contour is', area)
perimeter = cv.arcLength(cnt,True)
print('Perimeter of the contour is',perimeter)

x,y,w,h = cv.boundingRect(cnt)
cv.rectangle(img,(x,y),(x+w,y+h),(255,0,0),2)

##(x,y),radius = cv.minEnclosingCircle(cnt)
##center = (int(x),int(y))
##radius = int(int(radius)
##cv.circle(img,center,radius,(255,0,0),2)

cv.imshow('Contours',image)
cv.waitKey(0)
cv.destroyAllWindows()
