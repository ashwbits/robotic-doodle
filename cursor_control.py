import pyautogui
import cv2 as cv
import numpy as np

pyautogui.PAUSE = 1
pyautogui.FAILSAFE = False

##Move mouse cursor in a square pattern whitin the 4 coordinates provided
##for i in range(5):
##           pyautogui.moveTo(300,300, duration = 0.25)
##           pytautogui.moveTo(400,300, duration = 0.25)
##           pytautogui.moveTo(400,400, duration = 0.25)
##           pytautogui.moveTo(300,400, duration = 0.25)

## Move mouse cursor in a square pattern relative to its current position
for i in range(5):
    pyautogui.moveRel(100,0,duration = 0.25)
    pyautogui.moveRel(0,100,duration = 0.25)
    pyautogui.moveRel(-100,0,duration = 0.25)
    pyautogui.moveRel(0,-100,duration = 0.25)

cv.waitKey(0)
cv.destroyAllWindows()
