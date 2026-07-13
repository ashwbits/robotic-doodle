import cv2 as cv
import numpy as np
import pytesseract as pyt

image = cv.imread('Rotated_Image.png')

#Convert Black Text on White Background to White Text on Black Background
gray = cv.cvtColor(image,cv.COLOR_BGR2GRAY)
gray = cv.bitwise_not(gray)
ret,thresh = cv.threshold(gray,0,255,cv.THRESH_BINARY)
cv.imshow('thresholded',thresh)
cv.waitKey(1000)

#Find the Rectangle that bounds the text
coords = np.column_stack(np.where(thresh>0))
rect = cv.minAreaRect(coords)
angle = cv.minAreaRect(coords)[-1]
print(angle)

#Determine Angle of Correction
if angle < -45:
    angle = -(90 + angle)
else:
    angle = -angle
print('Modified Angle is: (:.3f)'.format(angle) + 'degrees')

#Get the Affline Transformation Matrix & Rotate the Image
(h,w) = image.shape[:2]
center = (w//2,h//2)
M = cv.getRotationMatrix2D(center=center,angle=angle,scale=1.0)
rotated = cv.warpAffine(image,M,(w,h),
            flags = cv.INTER_CUBIC,
            borderMode = cv.BORDER_REPLICATE)

#Show the rotated image
cv.imshow('Rotated',rotated)
cv.waitKey(2000)
cv.destroyAllWindows()

#Extract the text from the rotated image and print text
text = pyt.image_to_string(rotated)
print(text)
