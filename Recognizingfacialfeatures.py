import cv2 as cv
import numpy as np
import dlib

#Initialize dlib's face detector(HOG-based)
detector = dlib.get_frontal_face_detector()
#create the facial landmark predictor
predictor = dlib.shape_predictor('shape_predictor.dat')

#Function to Convert the rectangle predicted by dlib
#to bounding box in OpenCV with the format(x,y,w,h)
def rect_to_bb(rect):
    x = rect.left()
    y = rect.top()
    W = rect.right()-x
    h = rect.bottom()-y
#return a tuple of (x,y,w,h)
    return(x,y,W,h)

#Function to convert the facial coordinates recognized by the predictor into Numpy array,
#to ease further usage of his points
def shape_to_np(shape, dtype="int"):
    #initialize the list of (x,y)-coordinates
    coords = np.zeros((68,2), dtype=dtype)

        #Loop over the 68 facial landmarks and convert them to a 2-tuple of (x,y)-coordinates
    for i in range(0,68):
        coord[i] = (shape.part(i).x,shape.part(i).y)

        #Return the list of (x,y)-coordinates
    return coords

#insert file you need to recognize
image = cv.imread("Mona_lisa.jpg")
image = cv.cvtColor(image,cv.COLOR_BGR2GRAY)
gray = cv.cvtColor(image,cv.COLOR_BGR2GRAY)
#Detect Faces in the Grayscale Image
rects = detector(gray,1)

#Loop over each face, to draw a rectangle around it
for i in range(0,len(rects)):
    #Convert dlib's rectangle to a OpenCV style bounding box
    #[(i.e.,(x,y,w,h)], then draw the face bounding box
    (x,y,W,h) = rect_to_bb(rect[i])
    cv.rectangle(image,(x,y),(x+W,y+h),(0,255,2),2)

    #Show the face number
    cv.putText(image,"Face:#{}".format(i+1),(x-10,y-10),
               cv.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),2)
    #dETERMINE THE FACIAL LANDMARKS(x,y)-coordinates into a numpy array
    shape = predictor(gray,rects[i])

    #Convert the facial landmark(x,y)-coordinates into numpy array
    shape = shape_to_np(shape)

    #Loop over the (x,y)-coordinate for the facial landmarks and draw them on the image
    for (x,y)in shape:
        cv.circle(image,(x,y),3,(255,255,255),-1)

#Print number of faces deleted
print("Number of faces detected is:",len(rects))
#Show the output image with the face detections + facial landmarks
cv.imshow("output",image)
cv.waitKey(0)
cv.destroyAllWindows()
