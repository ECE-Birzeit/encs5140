import time
import RPi.GPIO as GPIO
import os

# Setup GPIO mode and pins
GPIO.setmode(GPIO.BOARD)
GPIO.setup(11, GPIO.OUT)  # LED pin
GPIO.setup(23, GPIO.IN)   # PIR sensor pin

while True:
    # Check if motion is detected
    if GPIO.input(23) == True:
        print("Motion Detected")
        GPIO.output(11, GPIO.HIGH)  # Turn on LED
        # Capture image
        os.system("fswebcam -d /dev/video0 -r 640x480 /home/pi/pic.jpeg")
    else:
        print("There is No Motion Detected")
        GPIO.output(11, GPIO.LOW)   # Turn off LED

    time.sleep(1)  # Delay for 1 second
