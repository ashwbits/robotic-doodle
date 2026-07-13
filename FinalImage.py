import cv2 as cv
import numpy as np
import pytesseract
from tkinter.filedialog import askopenfilename

# Open a file dialog to select an image file
filename = askopenfilename()

#Load the image
image = cv.imread(filename)

#Defining the end points of the image
pts1 = np.float32([[110,190],[600,75],[725,315],[185,490]])
pts2 = np.float32([[100,100],[700,100],[700,500],[100,500]])

#Calculates perspective transform from the given points
M = cv.getPerspectiveTransform(pts1,pts2)

#Apply the perspective transform to the image
dst = cv.warpPerspective(image,M,(800,600))

#Convert the transformed image to grayscale
dst_gray = cv.cvtColor(dst,cv.COLOR_BGR2GRAY)

#Smoothing
dst_gray_smooth = cv.GaussianBlur(dst_gray,(5,5),0)

#Thresholding
ret, dst_gray_smooth_thresh = cv.threshold(dst_gray_smooth,180,255,cv.THRESH_BINARY)

#Canny edge detection
dst_gray_smooth_edge = cv.Canny(dst_gray_smooth_thresh,150,300)

#Find contours
contours,heirarchy = cv.findContours(dst_gray_smooth_edge,cv.RETR_TREE,cv.CHAIN_APPROX_NONE)

#Find the contour with four corners
for contour in contours:
    perimeter = cv.arcLength(contour,True)
    approx = cv.approxPolyDP(contour,0.02*perimeter,True)
    if len(approx) == 4:
        (x,y,w,h) = cv.boundingRect(approx)
        final_image = cv.rectangle(dst,(x,y),(x+w,y+h),(255,0,0),3)
        break #Exit the loop after finding the first contour with for corners

#Display the original image
cv.imshow('Original', image)
cv.waitKey(2000)

#Display the transformed image
cv.imshow('Detected',image)
cv.waitKey(2000)
cv.destroyAllWindows()

#Extract text from the final image
text = pytesseract.image_to_string(final_image)
print(text)
