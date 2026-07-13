import cv2 as cv
import numpy as np


img = cv.imread('hazard10.jpg')

rows = img.shape[0]##Height
cols = img.shape[1]##Width

#Transformation matrix for translation

## Translate 100px in x-direction
##M = np.float32([[1,0,100],[0,1,0])

#### Translate 100px in 50px in y-direction
##M = np.float32([[1,0,0],[0,1,50]])

##Translate 100px in x-direction & 50px in y-direction
M = np.float32([[1,0,100],[0,1,50]])

#Apply Affline Transformation with the above matrix
dst = cv.warpAffine(img,M,(cols,rows))

cv.imshow('Original',img)
cv.imshow('Translated',dst)

cv.waitKey(0)
cv.destroyAllWindows()
