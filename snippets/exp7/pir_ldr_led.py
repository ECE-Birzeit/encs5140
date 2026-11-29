import time
import RPi.GPIO as GPIO
import os

# Parameterized values
DEBUG = 1
MOTION_PIN = 23  # Board pin for motion sensor
RC_PIN = 38      # Board pin for LDR
LED_PIN = 11     # Board pin for LED
THRESHOLD = 20   # Threshold for the LDR

# Setup GPIO
GPIO.setmode(GPIO.BOARD)
GPIO.setup(LED_PIN, GPIO.OUT)

def RCtime(RCpin):
    reading = 0
    GPIO.setup(RCpin, GPIO.OUT)
    GPIO.output(RCpin, GPIO.LOW)
    time.sleep(0.1)

    GPIO.setup(RCpin, GPIO.IN)
    while (GPIO.input(RCpin) == GPIO.LOW):
        reading += 1
    return reading

def motion(mpin):
    GPIO.setup(mpin, GPIO.IN)
    motionstate = GPIO.input(mpin)
    return motionstate

while True:
    if motion(MOTION_PIN) == True and RCtime(RC_PIN) > THRESHOLD:
        print("Motion Detected - Light Off")
        GPIO.output(LED_PIN, False)
        time.sleep(2)

    elif motion(MOTION_PIN) == True and RCtime(RC_PIN) < THRESHOLD:
        print("Motion Detected - Light On")
        GPIO.output(LED_PIN, True)

    elif motion(MOTION_PIN) == False and RCtime(RC_PIN) > THRESHOLD:
        print("No Motion - Light Off")
        GPIO.output(LED_PIN, False)

    time.sleep(0.1)
