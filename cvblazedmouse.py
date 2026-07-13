import numpy as np          # Library for numerical operations (arrays, matrices)
import cv2 as cv            # OpenCV library for computer vision
import pyautogui            # Library to control mouse and keyboard

# Start capturing video from the default webcam (camera index 0)
cam = cv.VideoCapture(0)

# HSV color range for detecting YELLOW object
lower_yellow = np.array([20,100,100])
upper_yellow = np.array([40,255,255])

# HSV color range for detecting GREEN object
lower_green = np.array([50,100,100])
upper_green = np.array([80,255,255])

# Infinite loop to continuously read frames from the webcam
while True:

    # Capture a frame from the camera
    ret, frame = cam.read()

    # If frame is not captured properly, exit the loop
    if not ret:
        print("Camera error")
        break

    # Flip the frame horizontally (mirror effect)
    frame = cv.flip(frame,1)

    # Get width and height of the frame
    w = frame.shape[1]
    h = frame.shape[0]

    # Apply Gaussian blur to smooth the image and reduce noise
    image_smooth = cv.GaussianBlur(frame,(7,7),0)

    # Create a black mask with the same size as the frame
    mask = np.zeros_like(frame)

    # Define a white square region (ROI = Region of Interest)
    # Only this region will be processed for color detection
    mask[50:350, 50:350] = [255,255,255]

    # Apply mask to the blurred image so only ROI remains
    image_roi = cv.bitwise_and(image_smooth,mask)

    # Draw a rectangle on the original frame to show the ROI area
    cv.rectangle(frame,(50,50),(350,350),(0,0,255),2)

    # Draw vertical grid lines inside the rectangle
    cv.line(frame,(150,50),(150,350),(0,0,255),1)
    cv.line(frame,(250,50),(250,350),(0,0,255),1)

    # Draw horizontal grid lines inside the rectangle
    cv.line(frame,(50,150),(350,150),(0,0,255),1)
    cv.line(frame,(50,250),(350,250),(0,0,255),1)

    # Convert the ROI from BGR color space to HSV
    # HSV makes color detection easier than BGR
    image_hsv = cv.cvtColor(image_roi,cv.COLOR_BGR2HSV)

    # Create a binary mask where yellow colors become white
    image_threshold = cv.inRange(image_hsv,lower_yellow,upper_yellow)

    # Find contours (shapes) in the thresholded image
    contours, hierarchy = cv.findContours(image_threshold,cv.RETR_TREE,cv.CHAIN_APPROX_NONE)

    # If at least one contour is detected
    if len(contours)!=0:

        # Calculate the area of each contour
        areas = [cv.contourArea(c) for c in contours]

        # Find the index of the contour with the largest area
        max_index = np.argmax(areas)

        # Select the largest contour (assumed to be the tracked object)
        cnt = contours[max_index]

        # Calculate moments of the contour (used to find center)
        M = cv.moments(cnt)

        # Avoid division by zero
        if M['m00']!=0:

            # Calculate centroid (center point) of the contour
            cx = int(M['m10']/M['m00'])
            cy = int(M['m01']/M['m00'])

            # Draw a green circle at the centroid
            cv.circle(frame,(cx,cy),4,(0,255,0),-1)

            # Determine horizontal mouse movement based on x-position
            if cx < 150:
                dist_x = -20        # move mouse left
            elif cx > 250:
                dist_x = 20         # move mouse right
            else:
                dist_x = 0          # stay still

            # Determine vertical mouse movement based on y-position
            if cy < 150:
                dist_y = -20        # move mouse up
            elif cy > 250:
                dist_y = 20         # move mouse down
            else:
                dist_y = 0          # stay still

            # Move the mouse relative to its current position
            pyautogui.moveRel(dist_x,dist_y,duration=0.25)

    # Detect green color for clicking
    image_threshold_green = cv.inRange(image_hsv,lower_green,upper_green)

    # Find contours of green objects
    contours_green, hierarchy = cv.findContours(image_threshold_green,cv.RETR_TREE,cv.CHAIN_APPROX_NONE)

    # If a green object is detected
    if len(contours_green)!=0:

        # Perform a mouse click
        pyautogui.click()

        # Wait 1 second to avoid multiple rapid clicks
        cv.waitKey(1000)

    # Display the processed frame
    cv.imshow('Frame',frame)

    # Press ESC key (27) to exit the program
    if cv.waitKey(10) == 27:
        break

# Release the webcam
cam.release()

# Close all OpenCV windows
cv.destroyAllWindows()
