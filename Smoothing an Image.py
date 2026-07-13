import cv2 as cv
import numpy as np
from matplotlib import pyplot as plt

#img = cv.imread('opencv-logo.png') #Used for blur and gaussian blur
#img = cv.imread('lens.jpg')        #Used for median
img = cv.imread('lens.jpg')         #Used for  bilateral filter

## blur = cv,blur(img,(5,5))
gaussian_blur = cv.GaussianBlur(img,(5,5),0)
##median = cv.medianBlur(img,5)
bilateral = cv.bilateralFilter(img,9,75,75)

plt.subplot(131)
plt.imshow(img)
plt.title('Original')
plt.xticks([])
plt.yticks([])

plt.subplot(133)
plt.imshow(gaussian_blur)
plt.title('Gaussian_Blur')
plt.xticks([])
plt.yticks([])

plt.subplot(133)
plt.imshow(bilateral)
plt.title('Bilateral Blur')
plt.xticks([])
plt.yticks([])

plt.show()
