---
title: Applications on Raspberry Pi
short: Raspberry Pi
description: Write Python programs on a Raspberry Pi that read a PIR sensor and an LDR, capture webcam images, detect faces with OpenCV and read serial data from an Arduino.
part: "Raspberry Pi Module"
outline: deep
---

# Applications on Raspberry Pi

This lab introduces the Raspberry Pi, a credit-card-sized computer. You use its GPIO pins from Python to read a PIR motion sensor and an LDR, and to drive an LED. Then you add a web camera, run face detection with OpenCV, and read data from an Arduino over USB serial.

No Raspberry Pi experience is needed. Some knowledge of Linux and Python helps.

## Objectives

- Introduce the Raspberry Pi and its functions.
- Understand the general-purpose input/output (GPIO) pins and what they are used for.
- Program the Raspberry Pi in Python to control hardware and read sensors.
- Use OpenCV for computer vision applications such as face detection.
- Connect the Raspberry Pi to an Arduino to extend what it can do.

## Tools required

| Item | Notes |
| --- | --- |
| Raspberry Pi 2 Model B | With the libraries from [Raspberry Pi setup](/setup/raspberry-pi). |
| PIR motion sensor | |
| LED and 300 Ω resistor | |
| LDR and 1 µF capacitor | Part 2. |
| Breadboard and wires | |
| USB web camera | Parts 3 and 4. |
| Arduino, potentiometer | Part 5. |
| Thonny (Python IDE) | See [Raspberry Pi setup](/setup/raspberry-pi#_1-thonny). |
| Terminal emulator and a file editor | LXTerminal and `nano` on the Raspberry Pi. |
| Arduino IDE | Installed on the Raspberry Pi. See [Raspberry Pi setup](/setup/raspberry-pi#_6-arduino-and-the-raspberry-pi). |

## Background

### What is a Raspberry Pi?

The Raspberry Pi is a small, low-cost, versatile computer for learning, experimenting and hardware interfacing. It works like a normal computer: it runs several versions of Linux, browses the web, handles email and runs office applications. It also has strong programming and hardware features.

#### Raspberry Pi versions

Several versions have been released, each with better performance and features:

- **Original Raspberry Pi:** Broadcom BCM2835 SoC, ARM1176JZF-S 700 MHz processor, VideoCore IV GPU and 256 MB of RAM (later 512 MB). It used SD or microSD cards for storage.
- **Raspberry Pi 2:** Introduced in February 2015. Broadcom BCM2836 SoC, quad-core ARM Cortex-A7 CPU (900 MHz), VideoCore IV dual-core GPU and 1 GB of RAM. Its other specifications are close to the Model B+.

### The Raspberry Pi board

This lab uses the **Raspberry Pi 2 Model B**. Figure 1 shows its components.

![Raspberry Pi board with the GPIO header, USB ports, Ethernet, HDMI, camera and display connectors labelled](/images/exp7/pi-board.png)

*Figure 1: Raspberry Pi 2 board components [1]*

Table 1 compares it with the Model B+ and Model A+.

| Feature | Model B+ | Model A+ | Model B (Pi 2) |
| --- | --- | --- | --- |
| Processor | BCM2835 | BCM2835 | BCM2836 |
| CPU speed | 700 MHz | 700 MHz | 900 MHz |
| RAM | 512 MB | 256 MB | 1 GB |
| USB ports | 4 | 1 | 4 |
| GPIO pins | 40 | 40 | 40 |

*Table 1: Comparison of Raspberry Pi models*

### GPIO pins

The GPIO (General Purpose Input/Output) pins along the edge of the board connect the Raspberry Pi to the outside world. You can think of each pin as a switch. As an input, you read whether it is on or off. As an output, the Raspberry Pi turns it on or off. 26 of the 40 pins are GPIO pins. The others are power or ground.

GPIO voltage levels are 3.3 V and are **not 5 V tolerant**. The board has no over-voltage protection. A voltage near 3.3 V reads as logic one, and a voltage near 0 V reads as logic zero.

![The 40-pin GPIO header of the Raspberry Pi with pin numbers and functions](/images/exp7/pi-gpio.png)

*Figure 2: Raspberry Pi 2 GPIO pins [2]*

::: warning
Applying 5 V to a GPIO pin can damage the board.
:::

#### What are the pins for?

You can program the pins to interact with the real world. An input can come from a switch, a sensor, or a signal from another computer or device. An output can do anything from turning on an LED to sending data to another device. If the Raspberry Pi is on a network, you can control attached devices from anywhere, and they can send data back.

### Programming the Raspberry Pi

The Raspberry Pi Foundation recommends Python for learners. Any language that compiles for ARMv6 works, so you are not limited to Python. C, C++, Java, Scratch and Ruby come installed by default.

Python is a dynamic, interpreted (bytecode-compiled) language. Source code has no type declarations for variables, parameters, functions or methods. This keeps code short and flexible, but you lose compile-time type checking. Python tracks the types of all values at run time and reports code that does not make sense as it runs.

To learn Python, see the [Python tutorial on TutorialsPoint](http://www.tutorialspoint.com/python/index.htm).

### Sensors

#### PIR motion sensor

PIR sensors detect motion by measuring infrared radiation. They are widely used in security and automation systems. They sense whether a human has moved into or out of range. They are small, cheap, low-power, easy to use and do not wear out, so they are common in home and business appliances. They are also called PIR, "Passive Infrared", "Pyroelectric" or "IR motion" sensors.

![A PIR motion sensor and its pins and adjustments](/images/exp7/pir-sensor.png)

*Figure 3: PIR motion sensor [3]*

A PIR sensor is built around a pyroelectric sensor that detects infrared radiation. Everything emits some low-level radiation, and the hotter an object is, the more it emits. The sensor in a motion detector is split into two halves, because it must detect motion (change), not the average IR level. The two halves are wired to cancel each other. If one half sees more or less IR than the other, the output swings high or low. Figure 4 gives more detail.

![Detection range adjuster of the PIR sensor: about 3 m to 7 m, with a 110 degree detectable area](/images/exp7/pir-range.png)

![Time delay adjuster of the PIR sensor: about 3 seconds to 5 minutes](/images/exp7/pir-delay.png)

![Repeat trigger selector jumper: single trigger mode and repeatable trigger mode](/images/exp7/pir-trigger-jumper.png)

![Output waveforms of the PIR sensor in single trigger mode and repeatable trigger mode](/images/exp7/pir-trigger-modes.png)

*Figure 4: Overview of PIR motion sensors [4]*

### Libraries, camera, OpenCV and Arduino

The original lab introduction also covers the software you install on the Raspberry Pi: the `RPi.GPIO` library, the Raspberry Pi camera, a web camera, OpenCV and the Arduino link. These steps are in [Raspberry Pi setup](/setup/raspberry-pi). Complete them before the procedure.

OpenCV is an open-source computer vision library originally developed by Intel. It is free for commercial and research use under a BSD license. It runs on Mac OS X, Windows and Linux and focuses on real-time image processing. If Intel's Integrated Performance Primitives are present, OpenCV uses these optimized routines to speed itself up.

OpenCV on the Raspberry Pi includes:

- Real-time capture.
- Video file import.
- Basic image treatments, such as brightness, contrast and threshold.
- Object detection, such as face and body detection.
- Bubble detection.

OpenCV is written mainly in C++, with full interfaces in Python, Java and MATLAB/OCTAVE (as of version 2.5). Wrappers for C, Perl, Ch, Ruby and other languages encourage wider use.

## Procedure

### Part 1: PIR motion detector

In this part you connect a PIR sensor and an LED to the Raspberry Pi. The LED turns on when the sensor detects motion. All programs in this lab call `GPIO.setmode(GPIO.BOARD)`, so the numbers in the code are **physical header pin numbers** (Figure 2), not BCM GPIO numbers. The table gives both.

| Component pin | Physical pin (BCM name) |
| --- | --- |
| PIR VCC | Pin 1 (3.3 V) |
| PIR GND | Pin 6 (GND) |
| PIR output | Pin 23 (GPIO11) |
| LED positive leg, through a 300 Ω resistor | Pin 11 (GPIO17) |
| LED short (negative) leg | GND |

::: info Correction
The original manual calls pin 23 "GPIO 16". Physical pin 23 is BCM GPIO11, and Figure 5 and the code (`GPIO.setup(23, GPIO.IN)` in board mode) both use physical pin 23. Wire to physical pin 23.
:::

![Breadboard wiring of the PIR sensor and an LED to the Raspberry Pi](/images/exp7/pir-led-wiring.png)

*Figure 5: PIR sensor with Raspberry Pi connection*

<<< @/snippets/exp7/pir_led.py{python}

1. Wire the circuit as in the table and Figure 5.
2. Open **LXTerminal** from the toolbar.
3. Go to the folder where you save code:

   ```sh
   cd /home/pi
   ```

4. Create a new folder, where `folder name` is a name you choose:

   ```sh
   mkdir "folder name"
   ```

5. Enter the folder:

   ```sh
   cd "folder name"
   ```

6. Open the editor, where `program name` is a name you choose:

   ```sh
   sudo nano "program name".py
   ```

7. Write the code above in the editor.
8. Save: press <kbd>Ctrl</kbd>+<kbd>X</kbd>, then <kbd>Y</kbd>, then <kbd>Enter</kbd>.
9. Run the program:

   ```sh
   sudo python program_name.py
   ```

<Checklist id="part1" title="Part 1 checklist">

- Does the terminal print "Motion Detected" when you move in front of the sensor?
- Does the LED turn on with the message and off with "There Is No Motion"?

</Checklist>

### Part 2: PIR with LED and LDR

The Raspberry Pi cannot read analog signals, and the LDR (Light Dependent Resistor) gives an analog output. This part reads the LDR without an ADC, using a basic property of resistors and capacitors.

An uncharged capacitor connected to power (here 3.3 V) through a resistor charges slowly. The larger the resistor, the slower it charges. The program measures how long the capacitor takes to charge. That time shows the LDR resistance, so it shows the light level.

::: info
This technique works only with sensors that behave like resistors. It does not work with sensors that give a pure analog output, such as an IR distance sensor. It is less precise than an ADC, and timing variations on the Raspberry Pi can affect it, especially when the system is under load.
:::

Keep the PIR sensor and LED from Part 1 connected, and add the LDR circuit:

| Component | Physical pin (BCM name) |
| --- | --- |
| LDR, first leg | Pin 38 (GPIO20) |
| LDR, second leg | 3.3 V |
| 1 µF capacitor, first leg | Pin 38 (GPIO20) |
| 1 µF capacitor, second leg | GND |

::: info Correction
The original manual says to connect the LDR and capacitor to "GPIO 18" (physical pin 12). The code sets `RC_PIN = 38` in board mode, and Figure 6 shows the wire on physical pin 38, which is BCM GPIO20. Wire to physical pin 38.
:::

![Breadboard wiring of the PIR sensor, LED and LDR with a capacitor on the Raspberry Pi](/images/exp7/ldr-wiring.png)

*Figure 6: LDR with Raspberry Pi connection*

<<< @/snippets/exp7/pir_ldr_led.py{python}

1. Add the LDR and capacitor to the circuit.
2. Write the code above in a new program, as in Part 1.
3. Run the program.
4. Move in front of the sensor, and cover and uncover the LDR.

<Checklist id="part2" title="Part 2 checklist">

- Does the terminal print a different message when you cover and uncover the LDR?
- Does the LED respond to both the motion and the light level?

</Checklist>

### Part 3: Smart camera

Combine the previous parts to build a simple smart camera. When the PIR sensor detects motion, the program captures an image from a web camera.

Use the circuit from Part 1: PIR sensor, LED and 300 Ω resistor. Connect the web camera to a USB port.

1. Install the `fswebcam` utility, as described in [Raspberry Pi setup](/setup/raspberry-pi#_4-web-camera).
2. Capture a test image:

   ```sh
   fswebcam -d /dev/video0 -r 640x480 pic.jpeg
   ```

   The image is saved in `/home/pi`.

3. Create a new folder, enter it and open the editor, as in Part 1.
4. Write the following Python code in the editor.

<<< @/snippets/exp7/smart_camera.py{python}

5. Save the code and run it as in Part 1.

**Notes**

- `import os` lets the program run system commands, such as capturing an image from the web camera.
- `os.system(command)` runs the `fswebcam` command to capture the image.

<Checklist id="part3" title="Part 3 checklist">

- Does the `fswebcam` command save `pic.jpeg` in `/home/pi`?
- Does the program capture a new image when you move in front of the sensor?

</Checklist>

### Part 4: Face detection

Face detection is one of the applications you can build with the Raspberry Pi and OpenCV. OpenCV must be installed, as in [Raspberry Pi setup](/setup/raspberry-pi#_5-install-opencv).

1. Go to the folder that holds the face detection files:

   ```sh
   cd /home/pi/Face
   ```

2. Run the face detection program with the web camera (device `0`):

   ```sh
   python facedetect.py --cascade=face.xml 0
   ```

<Checklist id="part4" title="Part 4 checklist">

- Does the program open a window with the camera image?
- Does it mark your face when you look at the camera?

</Checklist>

### Part 5: Arduino with Raspberry Pi

In this part the Arduino sends data to the Raspberry Pi through serial communication.

Requirements: Raspberry Pi, Arduino, potentiometer, wires and breadboard.

::: tip
Connect the potentiometer to the breadboard first. This avoids wiring errors and holds the potentiometer firmly in place.
:::

The Python serial library must be installed, as in [Raspberry Pi setup](/setup/raspberry-pi#_6-arduino-and-the-raspberry-pi).

1. Connect the Arduino to the Raspberry Pi.
2. Connect the potentiometer to the Arduino.
3. Open the Arduino IDE on the Raspberry Pi. Write an Arduino sketch that reads the potentiometer value and prints it to the Serial Monitor.
4. Write the following code on the Raspberry Pi. The Arduino port is `/dev/ttyACM0`, the baud rate is 9600 and the timeout is 1 second.

<<< @/snippets/exp7/arduino_serial.py{python}

<Checklist id="part5" title="Part 5 checklist">

- Does the Arduino Serial Monitor show the potentiometer value?
- Does the Python program on the Raspberry Pi print the same values?
- Do the values change when you turn the potentiometer?

</Checklist>

## References

1. Raspberry Pi GPIO. Instructables. [instructables.com/Raspberry-Pi-GPIO](https://www.instructables.com/Raspberry-Pi-GPIO/). Last accessed 17 February 2025.
2. Controlling Multiple LEDs Using Raspberry Pi's GPIO Ports. MaskaraVivek. [maskaravivek.com](https://www.maskaravivek.com/post/controlling-multiple-leds-using-raspberry-pis-gpio-por). Last accessed 17 February 2025.
3. PIR Motion Sensor. Arduino Learn. [arduinolearn.github.io/pir.html](https://arduinolearn.github.io/pir.html). Last accessed 17 February 2025.
4. Arduino Motion Sensor Tutorial. Arduino Get Started. [arduinogetstarted.com](https://arduinogetstarted.com/tutorials/arduino-motion-sensor). Last accessed 17 February 2025.
