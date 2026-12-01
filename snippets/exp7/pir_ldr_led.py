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
        if reading > 100000:   # LDR or capacitor not connected: stop waiting
            break
    return reading

def motion(mpin):
    GPIO.setup(mpin, GPIO.IN)
    motionstate = GPIO.input(mpin)
    return motionstate

while True:
    # Read each sensor once per loop, so every test uses the same readings
    moving = motion(MOTION_PIN)
    light = RCtime(RC_PIN)

    if moving == True and light > THRESHOLD:
        print("Motion Detected - Light Off")
        GPIO.output(LED_PIN, False)
        time.sleep(2)

    elif moving == True and light <= THRESHOLD:
        print("Motion Detected - Light On")
        GPIO.output(LED_PIN, True)

    else:
        print("No Motion - Light Off")
        GPIO.output(LED_PIN, False)

    time.sleep(0.1)
