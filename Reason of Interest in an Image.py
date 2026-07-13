import cv2 as cv
import numpy as np
from matplotlib import pyplot as plt

img = cv.imread('hazard10.jpg')
cv.imshow('image',img)

#Use matplotlib to find the pixel range of the ball
img_RGB = cv.cvtColor(img,cv.COLOR_BGR2RGB)

#plt.axis('off')
#plt.imshow(img_RGB)
#plt.show()


ball = img[235:295,465:530]

#Convert the ball region to white
#ball=([255,255,255])
#img[235:295,465:530] = ball
#cv.imshow('image',img)

#Replicate the ball to an additional ball
img[235:295,565:630] = ball
cv.imshow('ROI',img)


cv.waitKey(0)
cv.destroyAllWindows()
