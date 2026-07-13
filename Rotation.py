import cv2 as cv
import numpy as np


img = cv.imread("hazard10.jpg")

rows = img.shape[0]
cols = img.shape[1]

#Rotation matrix

###Center of Rotation
##M = cv.getRotationMatrix2D[((cols)/2.0),90,1)

#Center of Rotation - Center of Image, 45 degrees, Scale = 0.5
M = cv.getRotationMatrix2D(((cols)/2.0,(rows)/2.0),45,0.5)


#Apply Affine Transformation with above matrix
dst = cv.warpAffine(img, M,(cols,rows))

cv.imshow('Original',img)
cv.imshow('Rotated',dst)

cv.waitKey(0)
cv.destroyAllWindows()
