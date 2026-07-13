import cv2
import numpy as np
import dlib

#initialize dlib's face detector(HOG-based) and the create the facial landmark predictor
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor('shape_predictor.dat')

#Only for mouth recognition, enter cooordinates representing only youth
(mStart,mEnd) = (48,67)
smile_constant = 5
counter = 0
selfie_number = 0

#Function to COnvert the rectangle predicted bby dlib
#to bounding box in OpenCV with the format(x,y,w,h)
def rect_to_bb(rect):
    x = rect.left()
    y = rect.top()
    w = rect.right()-x
    h = rect.bottom()-y
#return a tuple of (x,y,w,h)
    return(x,y,w,h)

#Function to convert thefacial coordinates recognized by the predictor into Numpy array,
#to ease further usage of the points

def shape_to_np(shape, dtype = 'int'):
    #Initialize the list of (x,y)-coordinates
    coords = np.zeros((68,2), dtype=dtype)

    #Loop over the 68 facial landmarks and convert them to a 2-tuple of (x,y)-coordinates
    for i in range(0,68):
        coords[i] = (shape.part(i).x,shape.part(i).y)

    #Return the list of (x,y)-coordinates
    return coords
def smile(shape):
    left = shape[48]
    right = shape[54]

    #average of the points in the center of the mouth
    mid = (shape[51] + shape[62] + shape[66] + shape[57])/4

    #perpendicular Distance between the mid and the line joining left and right
    dist = np.abs(np.cross(right - left, left - mid)) / np.linalg.norm(right - left)
    return dist

#For Capturing Live Video
cam = cv2.VideoCapture(0)
while(cam.isOpened()):

    ret,image = cam.read()
    image = cv2.flip(image,1)
    gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)

    #Detect Faces in the Grayscale Image
    rects = detector(gray,1)

    #Loop over each face, to draw a rectangle around it
    for i in range (0,len(rects)):

        #Convert dlib's rectangle to an OpenCV-style bounding box
        #[i.e.,(x,y,w,h)], then draw the face bounding box
        (x,y,w,h) = rect_to_bb(rects[i])
        cv2.rectangle(image,(x,y),(x+w,y+h),(0,255,0),2)

        #Show the face number
        cv2.putText(image,"Face #{}".format(i+1),(x-10,y-10),
                cv2.FONT_HERSHEY_SIMPLEX,0.5,(0,255,0),2)
                
        #Determine the facial landmarks
        shape = predictor(gray,rects[i])

        #Convert the facial landmarks(x,y)-coordinates into a numpy array
        shape = shape_to_np(shape)
        mouth = shape[mStart:]

        #Loop over the (x,y)-coordinates for the facial landmarks and draw them on the image
        for(x,y) in mouth:
            cv2.circle(image,(x,y),2,(0,255,255),1)
        #Smile paramenter from the mouth
        smile_para = smile(shape)

        cv2.putText(image,"SP:{:.2f}",format(smile_para),(100,50),
                cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,255,0),2)

        if smile_para > smile_constant:
            cv2.putText(image,"Smile Detected",(100,100),
                    cv2.FONT_HERSHEY_SIMPLEX,0.7,(0,255,0),2)

            counter +=1
            if counter >=15: #If smile is sustained for 15frames, take selfie
                selfie_number +=1
                ret, frame = cam.read()
                img_name = "smart_selfie_{}.png".format(selfie_number)
                cv2.imwrite(img_name,frame)
                print("()taken!".format(img_name))
                counter = 0 #Reset counter after selfie is taken
        else:
            counter = 0 #reset counter as smile is not detected in the frams


    cv2.imshow('live_face',image)
    key = cv2.waitKey(1)

    if key == 27:
        break

cam.release()
cv2.destroyAllWindows()



    
