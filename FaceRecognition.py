import cv2 as cv
import numpy as np
import dlib
#Initialize dlib's face detector (HOG_based)
detector = dlib.get_frontal_face_detector()
#Function to COnvert the rectangle predicted by dlib to bounding box in OpenCV with the format(x,y,w,h)
def rect_to_bb(rect):
    x = rect.left()
    y = rect.top()
    w = rect.right()-x
    h = rect.bottom()-y
#return a tuple of (x,y,w,h)
    return(x,y,w,h)
image = cv.imread("groupphoto1.jpg")
gray = cv.cvtColor(image,cv.COLOR_BGR2GRAY)
#Detect Faces in the Grayscale Image
rects = detector(image,1)

#Loop over each face , to draw a rectangle from around it
for i in range (0,len(rects)):
    #Convert dlib's rectangle to a OpenCV-style bounding box (i.e,(x,y,w,h)], then draw the face bounding box
    (x,y,w,h) = rect_to_bb(rects [i])
    cv.rectangle(image,(x,y),(x+w,y+h),(0,255,0),2)
    #Show the face number
    cv.putText(image,"Face#()".format(i+1),(x-10,y-10),
            cv.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),2)
#Print the number of faces detected
print("Number of faces detected it", len(rects))

#Show the output image with the face detections + facial landmarks
cv.imshow("Output",image)
cv.waitKey(0)
cv.destroyAllWindows()
