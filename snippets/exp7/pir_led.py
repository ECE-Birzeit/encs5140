import time
import RPi.GPIO as GPIO

GPIO.setmode(GPIO.BOARD)
GPIO.setup(23, GPIO.IN)
GPIO.setup(11, GPIO.OUT)

while True:

    if GPIO.input(23) == True:
        print("Motion Detected")
        GPIO.output(11, 1)

    else:
        print("There Is No Motion")
        GPIO.output(11, 0)

    time.sleep(1)
