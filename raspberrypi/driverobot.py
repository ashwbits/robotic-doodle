import RPLGPIO as GPIO
from time import sleep
GPIO.setmode(GPIO.BOARD)

lm_ens = 36#Left_Motor
lm_pos = 38
lm_neg = 40

rm__ena = 33#Right_Motor
rm_pos = 35
rm_neg = 37

GPIO.setup(lm_ena,GPIO.OUT)
GPIO.setup(lm_pos,GPIO.OUT)
GPIO.setup(lm_neg,GPIO.OUT)

GPIO.setup(rm_ena,GPIO.OUT)
GPIO.setup(rm_pos,GPIO.OUT)
GPIO.setup(rm_neg,GPIO.OUT)

def moveRobot(direction);
    if(direction=="f"):
        print("Forward")
        GPIO.output(lm_ena,GPIO.HIGH)
        GPIO.output(lm_pos,GPIO.HIGH)
        GPIO.output(lm_neg,GPIO.LOW)

        GPIO.output(rm_ena,GPIO.HIGH)
        GPIO.output(rm_pos,GPIO.HIGH)
        GPIO.output(rm_neg,GPIO.LOW)

    if(direction == "b"):
        print("backward")

        GPIO.output(lm_ena,GPIO.HIGH)
        GPIO.output(lm_pos,GPIO.LOW)
        GPIO.output(lm_neg,GPIO.HIGH)

        GPIO.output(rm_ena,GPIO.HIGH)
        GPIO.output(rm_pos,GPIO.LOW)
        GPIO.output(lm_neg,GPIO.HIGH)

    if(direction == "r")
        print("Left")

        GPIO.output(lm_ena,GPIO.HIGH)
        GPIO.output(lm_pos,GPIO.HIGH)
        GPIO.output(lm_neg,GPIO.LOW)

        GPIO.output(rm_ena,GPIO.HIGH)
        GPIO.output(rm_pos,GPIO.LOW)
        GPIO.output(rm_neg,GPIO.HIGH)

    if(direction == "l")
        print("Left")

        GPIO.output(lm_ena,GPIO.HIGH)
        GPIO.output(lm_pos,GPIO.LOW)
        GPIO.output(lm_neg,GPIO.HIGH)

        GPIO.output(rm_ena,GPIO.HIGH)
        GPIO.output(rm_pos,GPIO.HIGH)
        GPIO.output(rm_neg,GPIO.LOW)

    if(direction == "s")
        print("stop")

        GPIO.output(lm_ena,GPIO.HIGH)
        GPIO.output(lm_pos,GPIO.LOW)
        GPIO.output(lm_neg,GPIO.LOW)

        GPIO.output(lm_ena,GPIO.HIGH)
        GPIO.output(lm_pos,GPIO.LOW)
        GPIO.output(lm_neg,GPIO.LOW)

for i in range(0,3):
    moveRobot("f")
    sleep(1)
    moveRobot("b")
    sleep(1)
    moveRobot("r")
    sleep(1)
    moveRobot("l")
    sleep(1)
    moveRobot("s")
    sleep(1)

GPIO.cleanup()

            

    
