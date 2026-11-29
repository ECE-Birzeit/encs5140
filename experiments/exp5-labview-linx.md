---
title: LabVIEW with Arduino Using LINX
short: LabVIEW with LINX
description: Control an Arduino from LabVIEW with the LINX toolkit, reading an LDR and an ultrasonic sensor and driving an LED.
part: "LabVIEW Module"
outline: deep
---

# LabVIEW with Arduino Using LINX

In this lab you connect LabVIEW to an Arduino through the LINX toolkit. You switch an LED from a front panel, then read an LDR and an ultrasonic sensor, and use their values to decide what the LED does.

## Objectives

- Use LabVIEW to acquire and process sensor data.
- Interface LabVIEW with an Arduino using LINX.
- Implement ultrasonic and LDR sensors for real-time measurement.
- Use selection structures and case structures for decision-making in LabVIEW.
- Develop a graphical user interface for sensor-based applications.

## Tools required

| Item | Notes |
| --- | --- |
| LabVIEW | See [LabVIEW and LINX](/setup/labview). |
| LINX toolkit | Installed from VIPM. Also covered in [LabVIEW and LINX](/setup/labview). |
| NI-VISA driver | Also covered in [LabVIEW and LINX](/setup/labview). |
| Arduino Uno and USB cable | Loaded with the LINX firmware by the LINX Firmware Wizard. |
| LDR and fixed resistor | Voltage divider for Part 2. |
| HC-SR04 ultrasonic sensor | Part 3. |
| Potentiometer | Part 3. |
| LED and series resistor | Parts 2 and 3. Part 1 uses the on-board LED. |

## Background

### What is the LINX toolkit?

LINX is an open-source project by Digilent. It makes embedded application development with LabVIEW simpler. It has VIs for more than 30 common embedded sensors, and hardware-independent APIs for digital I/O, analog I/O, PWM, I2C, SPI and UART. With LINX you acquire data from a microcontroller and process it in LabVIEW.

### Why LINX?

LabVIEW makes working with an Arduino more productive because it offers:

- a graphical user interface to interact with the system,
- intuitive graphical programming,
- interactive tools for debugging,
- built-in functions for simple and complex tasks,
- an open API for full customisation.

Earlier, LIFA (LabVIEW Interface For Arduino) was used. LINX replaced it. LINX supports several devices, such as Arduino and chipKIT, fixes many LIFA problems and communicates much more efficiently.

### Getting started

Before Part 1, install LabVIEW, the LINX toolkit and the NI-VISA driver, and load the LINX firmware onto your Arduino. All the steps are in [LabVIEW and LINX](/setup/labview).

## Procedure

### Where to find the LINX blocks

| To do this | Go here |
| --- | --- |
| Configure the serial port | Front panel, **Modern**, **I/O**, **VISA Resource** |
| Open or close the LINX connection | Block diagram, **MakerHub**, **LINX** |
| Digital and analog read and write | Block diagram, **MakerHub**, **LINX**, **Peripheral**, then the function you need |
| Connect a DI/DO or AI/AO channel | Right-click the channel pin on the LINX block and choose **Create Control** |

### Part 1: Control LED 13 on the Arduino from LabVIEW

You control the built-in LED (pin 13) with a Boolean switch on the front panel. Figure 1 shows the front panel and block diagram.

![Front panel with STOP, Serial Port, Led Pin and a Boolean switch, and the block diagram with LINX Open, Digital Write and LINX Close](/images/exp5/led13-vi.png)

*Figure 1: Front panel and block diagram for controlling the LED.*

1. On the front panel, add a **VISA Resource** control named `Serial Port`, a numeric control named `Led Pin`, a Boolean switch named `Boolean` and a STOP button.
2. On the block diagram, add a LINX **Open** block, set to **Serial**. Wire `Serial Port` to it. This opens the serial connection between LabVIEW and the Arduino.
3. Add a While Loop. Pass the LINX connection wire through it.
4. Inside the loop, add **Digital Write 1 Chan** (**MakerHub**, **LINX**, **Peripheral**). Wire `Led Pin` to its channel input and the Boolean switch to its value input.
5. Wire the STOP button to the loop's conditional terminal.
6. After the loop, add a LINX **Close** block to end the connection properly.
7. Select the COM port in `Serial Port`, set `Led Pin` to `13` and run the VI. Use the switch to turn the LED on and off.

<Checklist id="part1" title="Part 1 checklist">

- Does the on-board LED turn on and off with the switch?
- Does the VI stop when you press STOP?

</Checklist>

### Part 2: LDR-guided system

You connect an LDR in a voltage divider and an LED to the Arduino. LabVIEW reads the light level, shows it on a gauge and switches the LED against a threshold.

Wire the LDR divider to an analog pin and the LED (with a series resistor) to a digital pin. Use the pin numbers you set in `Analog Channel` and `Led Pin` on the front panel.

The VI does the following.

1. It reads the LDR value with **Analog Read**.
2. It shows the value on a gauge.
3. It compares the value with a threshold.
   - Above the threshold: the string box shows "Light intensity is above threshold" and **Digital Write** turns the LED on.
   - Below the threshold: the string box shows "Light intensity is below threshold" and the LED turns off.

Figure 2 shows the front panel and block diagram.

![Front panel with Gauge and status string, and block diagram with Analog Read, a comparison, a Select block and Digital Write](/images/exp5/ldr-vi.png)

*Figure 2: LabVIEW front panel and block diagram for the LDR circuit with an LED.*

1. On the front panel, add `Serial Port` (VISA Resource), `Analog Channel`, `Led Pin` and `Light Intensity Threshold` (numeric controls), a `Gauge`, a string indicator `Light Intensity Status` and a STOP button.
2. On the block diagram, add LINX **Open** (**Serial**) before a While Loop and LINX **Close** after it, as in Part 1.
3. Inside the loop, add **Analog Read 1 Chan**. Wire `Analog Channel` to its channel input.
4. Wire the Analog Read output to the `Gauge`.
5. Add a **Greater?** comparison. Wire the Analog Read value and `Light Intensity Threshold` to its inputs so that the output is True when the reading is above the threshold.
6. Add a **Select** function. Create two string constants, `Light intensity is above threshold` and `Light intensity is below threshold`. Wire the comparison output to the selector and the two strings to the True and False inputs. Wire the Select output to `Light Intensity Status`.
7. Add **Digital Write 1 Chan**. Wire `Led Pin` to its channel input and the comparison output to its value input.
8. Wire the STOP button to the loop's conditional terminal.
9. Run the VI. Cover the LDR and shine a light on it. Watch the gauge, the status string and the LED.

<Checklist id="part2" title="Part 2 checklist">

- Does the gauge change when you cover the LDR?
- Does the status string change when the reading crosses the threshold?
- Does the LED follow the status string?

</Checklist>

### Part 3: Distance-activated LED system

You connect an ultrasonic sensor (HC-SR04), a potentiometer and an LED to the Arduino. The sensor's Trig pin is a digital output (DO) and its Echo pin is a digital input (DI).

Wire the sensor, the potentiometer and the LED to the pins you set on the front panel: `DO Channel (Trig)`, `DI Channel (Echo)`, `Potentiometer Pin` and `Led Pin` (a PWM pin, since the VI sets its duty cycle).

The VI does the following.

1. It reads the distance with the ultrasonic sensor and shows it in centimeters on a numeric indicator.
2. It compares the distance with a proximity threshold.
   - Object closer than the threshold: the VI reads the potentiometer with **Analog Read** and sets the LED brightness with PWM, using **Set Duty Cycle**.
   - Object farther than the threshold: the LED stays off.

Figure 3 shows the front panel and block diagram.

![Front panel with pin controls, threshold and two indicators, and block diagram with the ultrasonic block, a comparison and a case structure holding Analog Read and Set Duty Cycle](/images/exp5/ultrasonic-vi.png)

*Figure 3: LabVIEW front panel and block diagram for the ultrasonic sensor with an LED and a potentiometer.*

1. On the front panel, add `Serial Port` (VISA Resource), the numeric controls `DI Channel (Echo)`, `DO Channel (Trig)`, `Led Pin`, `Potentiometer Pin` and `Proximity Threshold`, the numeric indicators `Proximity in Centimeters` and `Potentiometer Voltage`, and a STOP button.
2. On the block diagram, add LINX **Open** (**Serial**) before a While Loop and LINX **Close** after it.
3. Inside the loop, add the HC-SR04 ultrasonic block from the LINX palette. Wire `DO Channel (Trig)` and `DI Channel (Echo)` to it. Wire its distance output to `Proximity in Centimeters`.
4. Add a **Greater?** comparison. Wire the distance and `Proximity Threshold` to it, so that the output is True when the object is farther than the threshold.
5. Wire the comparison output to a **Case Structure**.
6. In the **False** case (object closer), add **Analog Read 1 Chan** wired to `Potentiometer Pin` and show its value in `Potentiometer Voltage`. Add **Set Duty Cycle 1 Chan** (**MakerHub**, **LINX**, **Peripheral**, **PWM**). Wire `Led Pin` to its channel input and the potentiometer value to its duty cycle input.
7. The figure shows only the **False** case. The **True** case (object farther) must turn the LED off. A suggested way: in the **True** case, wire a constant `0` to a **Set Duty Cycle 1 Chan** on `Led Pin`. If the True case is left empty, the LED keeps its last brightness.
8. Wire the STOP button to the loop's conditional terminal.
9. Run the VI. Move your hand toward the sensor and turn the potentiometer.

<Checklist id="part3" title="Part 3 checklist">

- Does `Proximity in Centimeters` change as you move an object?
- Does the LED stay off when the object is beyond the threshold?
- Does the potentiometer change the LED brightness when the object is closer than the threshold?

</Checklist>
