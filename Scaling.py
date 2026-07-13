import numpy as np
import cv2 as cv

img = cv.imread('hazard10.jpg')

#DefaultMethod Preferable for Zooming - Quick
##res = cv.resize(img,(400,300),0,0,interpolation = cv.INTER_LINEAR)

#Preferred Method for Zooming - Slow
##res = cv.resize(img,None,fx=2,fy=2,interpolation = cv.INTER_CUBIC)

#Preferred Method for Shrinking
res = cv.resize(img,None,fx=0.5,fy=0.5,interpolation = cv.INTER_AREA)

cv.imshow('Original',img)
cv.imshow('Scaled',res)

print('Shape of Original Image,')
print(img.shape)
print('Shape of Resized Image.')
print(res.shape)

cv.waitKey(0)
cv.destroyAllWindows()
