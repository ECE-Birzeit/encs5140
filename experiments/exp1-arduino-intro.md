---
title: Introduction to Arduino
short: Introduction to Arduino
description: Read a light-dependent resistor with an Arduino Uno, then blink an LED from a hardware interrupt and from a Timer1 overflow interrupt.
part: "Arduino Module"
outline: deep
---

# Introduction to Arduino

This lab introduces the Arduino platform and its IDE. You measure light with a light-dependent resistor (LDR) and use it to drive an LED. Then you write two kinds of interrupts: a hardware interrupt from a push button and a software interrupt from Timer1.

## Objectives

- Become familiar with the Arduino Integrated Development Environment (IDE) for programming, debugging and uploading sketches.
- Understand the basic concepts and functions of the Arduino platform and its components.
- Learn how to interface light-dependent resistors (LDRs) with an Arduino to measure light intensity.
- Develop skills in implementing hardware and software interrupts on an Arduino.

## Tools required

| Item | Notes |
| --- | --- |
| Arduino board | Arduino Uno |
| Light-dependent resistor (LDR) | Also called a photocell |
| Resistors | 10 kΩ for the LDR divider, one for the LED |
| LED and push button | Red LED for Part 1; push button for Part 2 |
| Breadboard and connecting wires | |
| Arduino IDE | See [Arduino IDE setup](/setup/arduino). |

## Background

### What is Arduino?

Arduino is a tool for making computers that can sense and control more of the physical world than your desktop computer. It is an open-source physical computing platform. It has two parts: a simple microcontroller board and a development environment for writing software for the board.

You can use Arduino to build interactive objects. It reads inputs from switches and sensors and controls lights, motors and other physical outputs. Arduino projects can run alone, or they can talk to software on your computer (for example Flash, Processing and MaxMSP). You can assemble the boards by hand or buy them assembled. The IDE is free to download.

The Arduino programming language is an implementation of Wiring, a similar physical computing platform that is based on the Processing multimedia programming environment.

### Why use Arduino?

Many other microcontroller platforms offer similar functions, for example the Parallax Basic Stamp, Netmedia's BX-24, Phidgets and MIT's Handyboard. All of them hide the messy details of microcontroller programming in an easy-to-use package. Arduino does the same, and it has some advantages for teachers, students and hobbyists:

- **Inexpensive.** Arduino boards cost less than most other platforms. The cheapest version can be assembled by hand, and even the pre-assembled boards cost less than \$50.
- **Cross-platform.** The Arduino software runs on Windows, macOS and Linux. Most microcontroller systems run on Windows only.
- **Simple, clear programming environment.** The IDE is easy for beginners and flexible enough for advanced users. It is based on the Processing environment, so students who learned Processing will find it familiar.
- **Open-source, extensible software.** The software is published as open-source tools. You can extend the language with C++ libraries. If you want the technical details, you can move from Arduino to the AVR C language it is based on, and you can add AVR C code directly to your Arduino programs.
- **Open-source, extensible hardware.** The Arduino is based on Atmel's ATmega8 and ATmega168 microcontrollers. The module plans are published under a Creative Commons license, so experienced designers can make their own version. Beginners can build the breadboard version to understand how it works and to save money.

### Photocells

A photocell is also called a photoresistor or an LDR (light-dependent resistor).

![A photocell](/images/exp1/ldr-photo.png)

Photocells are sensors that detect light. They are small, inexpensive, low-power and easy to use, and they do not wear out. For these reasons they appear in toys, gadgets and appliances. They are often called CdS cells (they are made of cadmium sulfide), light-dependent resistors (LDRs) and photoresistors.

A photocell is a resistor whose resistance (in ohms) changes with the amount of light on its squiggly face.

![Typical construction of a plastic-coated photocell](/images/exp1/ldr-construction.png)

*Figure 3: Typical construction of a plastic-coated photocell.*

### How to measure light using a photocell

The resistance of a photocell goes down as more light reaches its face. In the dark it looks like a very large resistor, up to 10 MΩ. The graph below shows the approximate resistance at different light levels. Every photocell is a little different, so use the graph as a guide only.

![Resistance versus illumination of a photocell](/images/exp1/ldr-resistance-curve.png)

The easiest way to measure a resistive sensor is to connect one end to power and the other end to a pull-down resistor to ground. The point between the fixed resistor and the photocell goes to an analog input of the microcontroller, such as an Arduino.

![LDR and 10 kΩ pull-down resistor forming a voltage divider](/images/exp1/ldr-divider.png)

The voltage divider rule gives the voltage at the analog input:

$$
V_o = V_{cc} \times \frac{R}{R + \text{Photocell}}
$$

The voltage is proportional to the inverse of the photocell resistance, which is in turn inversely proportional to the light level.

### Interrupts

An interrupt is a signal to the processor, sent by hardware or software, that says an event needs immediate attention. It tells the processor to stop the code it is running because of a high-priority condition. The processor suspends its current work, saves its state and runs a small program called an interrupt handler or interrupt service routine (ISR). The interruption is temporary. When the handler finishes, the processor resumes the code it was running.

There are two types of interrupts: hardware interrupts and software interrupts.

#### Hardware interrupts

A hardware interrupt is an electronic signal sent to the processor from an external device. The Arduino Uno has two external interrupts: `int.0` on digital pin 2 and `int.1` on digital pin 3. When the triggering event happens on one of these pins, the matching ISR runs.

The `attachInterrupt()` function sets the function to call when an external interrupt occurs.

```cpp
attachInterrupt(interrupt, function, mode)
```

| Parameter | Meaning |
| --- | --- |
| `interrupt` | The number of the interrupt (int). |
| `function` | The function to call when the interrupt occurs. It must take no parameters and return nothing. It is also called the interrupt service routine. |
| `mode` | When the interrupt triggers. See the table below. |

| Mode | Triggers when |
| --- | --- |
| `LOW` | The pin is low. |
| `CHANGE` | The pin changes value. |
| `RISING` | The pin goes from low to high. |
| `FALLING` | The pin goes from high to low. |

::: tip
Declare as `volatile` any variable that you change inside the attached function.
:::

#### Software interrupts

A software interrupt is caused either by an exceptional condition in the processor or by a special instruction that raises an interrupt when it runs. In this lab you use the interrupt caused by a Timer1 overflow.

Timer1 is a 16-bit hardware timer on the ATmega168/328. The chip has three hardware timers, and you can configure them in many ways. You program a timer through special registers: the prescaler, the mode of operation and other settings. The prescaler (divisor) sets Timer1's clock speed. It can be 1, 8, 64, 256 or 1024.

#### Timer registers

You change the timer behaviour through its registers. The most important ones are:

| Register | Name | Use |
| --- | --- | --- |
| `TCCRx` | Timer/Counter Control Register | Configure the prescaler here. |
| `TCNTx` | Timer/Counter Register | Holds the actual timer value. |
| `OCRx` | Output Compare Register | Compare the timer value to a set value. |
| `ICRx` | Input Capture Register | Capture external input signals (16-bit timer only). |
| `TIMSKx` | Timer/Counter Interrupt Mask Register | Enable or disable timer interrupts. |
| `TIFRx` | Timer/Counter Interrupt Flag Register | Shows a pending timer interrupt. |

![TCCR1A register](/images/exp1/tccr1a.png)

![TCCR1B register](/images/exp1/tccr1b.png)

The clock-select bits CS12, CS11 and CS10 in `TCCR1B` set the prescaler:

![Clock select bit settings](/images/exp1/prescaler-bits.png)

You can select a different clock source for each timer independently. The timer value is:

$$
\text{Timer value} = 2^{16} - \frac{16\ \text{MHz}}{\text{Prescaler} \times \text{Frequency}}
$$

To find the timer value for a frequency (for example 2 Hz with Timer1):

1. The CPU frequency is 16 MHz on the Arduino.
2. The maximum timer counter value is 256 for an 8-bit timer and 65536 for a 16-bit timer.
3. Divide the CPU frequency by the chosen prescaler: 16000000 / 256 = 62500.
4. Divide the result by the desired frequency: 62500 / 2 = 31250.
5. Check the result against the maximum counter value: 31250 is less than 65536, so the prescaler works.

If the result is greater than the maximum counter value, choose a larger prescaler.

## Procedure

### Part 1: Photocells

This sketch reads the analog voltage and uses it to set the brightness of a red LED. The darker it is, the brighter the LED. The LED must be on a PWM pin for this to work. The example uses pin 11.

| Component pin | Board pin |
| --- | --- |
| LDR, one end | 5V |
| LDR, other end | A0 |
| 10 kΩ resistor, one end | A0 |
| 10 kΩ resistor, other end | GND |
| LED anode, through a resistor | Pin 11 (PWM) |
| LED cathode | GND |

![LDR circuit with the LED on pin 11](/images/exp1/ldr-circuit.png)

<<< @/snippets/exp1/ldr.ino{cpp}

1. Build the circuit in the table and the figure.
2. Open the sketch in the Arduino IDE, then compile and upload it to the board.
3. Open the Serial Monitor from **Tools**, then **Serial Monitor**. It shows what the sketch sends with `Serial.println()`. Set it to 9600 baud.
4. Cover the LDR, then expose it to room light and to bright light. Note the readings.
5. Replace the two `TODO` limits (`DARK_LIMIT` and `LIGHT_LIMIT`; the original manual has `...??` here) with values that separate "Dark", "Light" and "bright" for your setup. Upload again.

![Serial Monitor showing the readings and their labels](/images/exp1/serial-monitor.png)

For more about interfacing hardware with Arduino, see [Interfacing with hardware](https://playground.arduino.cc/Main/InterfacingWithHardware/) in the Arduino Playground.

<RecordTable id="part1" title="Part 1 readings and limits">

| Light condition | Reading |
| --- | --- |
| Covered | |
| Room light | |
| Bright light | |
| Dark limit you chose | |
| Light limit you chose | |

</RecordTable>

<Checklist id="part1" title="Part 1 checklist">

- Does the LED get brighter as the LDR gets darker?
- Can you read the analog value and its label in the Serial Monitor?
- Did you set both limits so the three labels match what you see?

</Checklist>

### Part 2: Hardware interrupts

1. Connect a push button between digital pin 2 and GND on the Arduino Uno. The code turns on the pin's internal pull-up resistor, so no external resistor is needed.
2. Copy the code below into the Arduino IDE, then compile and upload it to the board.
3. Explain how the code works.

<<< @/snippets/exp1/hardware-interrupt.ino{cpp}

<Checklist id="part2" title="Part 2 checklist">

- Does the LED on pin 13 change state each time the button changes level?
- Can you explain why `state` is declared `volatile`?
- Can you explain what `CHANGE` does in `attachInterrupt()`?

</Checklist>

### Part 3: Software interrupts

1. Copy the code below into the Arduino IDE, then compile and upload it to the board.
2. Explain how the code works.

<<< @/snippets/exp1/timer-interrupt.ino{cpp}

<Checklist id="part3" title="Part 3 checklist">

- Does the LED on pin 13 blink without any button or wiring?
- Can you show where the 34286 preload comes from?
- Can you explain what the 256 prescaler and `TOIE1` do?

</Checklist>
