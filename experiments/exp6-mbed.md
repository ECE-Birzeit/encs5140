---
title: "Introduction to Mbed: Digital I/O, ADC and Timers"
short: Mbed
description: Program the mbed LPC1768 on the didactic board to blink LEDs, read a potentiometer, drive PWM, and use timers and interrupts.
part: "Mbed Module"
outline: deep
---

# Introduction to Mbed: Digital I/O, ADC and Timers

This lab introduces the mbed platform and the BZU didactic board. You write C++ programs in Mbed Studio, run them on an mbed LPC1768, and use the board's LEDs, LCD, potentiometer and push button. You also meet ADC, DAC, timers and interrupts.

## Objectives

- Become familiar with Mbed Studio for embedded system development.
- Use the Mbed software libraries and the hardware on the didactic board.
- Implement digital and analog signal processing techniques.
- Establish serial communication through USB and the LCD interface.
- Configure and use timers, interrupts and external communication protocols.

## Tools required

| Item | Notes |
| --- | --- |
| mbed LPC1768 on the BZU didactic board | Connected to the PC by USB. |
| Mbed Studio | Set up as described in [Mbed Studio](/setup/mbed). |
| Tera Term | Serial terminal. See [Mbed Studio](/setup/mbed#_4-configure-tera-term). |

## Background

### The mbed platform

The mbed platform provides free software libraries, hardware designs and online tools for rapid prototyping of products based on ARM microcontrollers. It includes a standards-based C/C++ SDK, a microcontroller HDK, supported development boards, an online compiler and online developer collaboration tools. Engineers and students use these to develop and test embedded applications quickly.

Rapid prototyping with mbed has these advantages:

- Object code transfers over USB, so no special programmer is needed.
- A 40-pin DIP package makes wiring on a protoboard easy.
- Efficient C++ libraries simplify programming.
- Online development tools mean no software installation.
- An active community offers forums and a wiki for support.

![Pinout diagram of the mbed LPC1768 showing the function of each pin](/images/exp6/mbed-pinout.png)

*Figure 1: Mbed pinout diagram*

The mbed module has many peripherals and interfaces, which makes it suitable for rapid prototyping. For the hardware specification, see the official [mbed schematic](https://os.mbed.com/media/uploads/chris/mbed-005.1.pdf).

### The didactic board

The didactic board holds the mbed module and the parts used in the experiments. It combines power management, control, analog and communication interfaces.

![The didactic board with the mbed module, LCD, push buttons and potentiometers](/images/exp6/didactic-board.png)

*Figure 2: Didactic board layout*

**Power management**

- External power supply.
- 5 V voltage regulator.
- Selector for the 5 V source (USB or regulator).

**Motor control**

- 1 chopper motor driver (LMD18200).
- 1 connector for a quadrature encoder.
- 1 connector for a reference position encoder.

**Human-machine interface (HMI) and analog inputs**

- 3 push buttons.
- 2 potentiometers.
- 1 LCD screen (2 x 16 characters).
- 1 analog input (BNC connector, filtered or unfiltered).
- 1 analog output (filtered or unfiltered).

**Communication interfaces**

- 1 Ethernet RJ-45 port.
- 1 USB host port.
- 1 I2C interface.

![Schematic diagram of the didactic board](/images/exp6/didactic-schematic.png)

*Figure 3: Schematic diagram of the didactic board*

### ADC, DAC and timers

#### Analog-to-Digital Converter (ADC)

An Analog-to-Digital Converter (ADC, A/D or A-to-D) converts a continuous physical quantity, typically voltage, into a digital number that represents its amplitude. The conversion quantizes the input, which always adds a small error. A Digital-to-Analog Converter (DAC) does the inverse.

An ADC usually samples the input periodically instead of converting once. The result is a sequence of digital values. It turns a continuous-time, continuous-amplitude analog signal into a discrete-time, discrete-amplitude digital signal.

![Sample and hold, quantification and digitalization of an analog signal](/images/exp6/adc-sampling.png)

*Figure 4: ADC: converting analog signals into digital data*

#### Successive approximation ADC

A common ADC type is the Successive Approximation Register (SAR) ADC. It uses a comparator to narrow down, step by step, a voltage range that contains the input. At each step it compares the input with the output of an internal DAC. That output is the midpoint of the current range. The process repeats until the required resolution is reached.

For example, take an input of 2 V and an initial range of 0 to 5 V:

- The ADC first compares 2 V with 2.5 V, the midpoint of 0 to 5 V. 2 V is lower, so the range becomes 0 to 2.5 V.
- Next it compares 2 V with 1.25 V, the midpoint of 0 to 2.5 V. 2 V is higher, so the range becomes 1.25 V to 2.5 V.
- The process continues until the required precision is reached.

![Transfer function of a 12-bit ADC, with step size delta V equal to Vmax divided by 4096](/images/exp6/adc-12bit.png)

*Figure 5: 12-bit ADC, resolution ΔV = Vmax/4096*

![Block diagram of a successive approximation register ADC with a comparator, a DAC and the SAR](/images/exp6/sar-adc.png)

*Figure 6: Successive approximation register (SAR)*

#### Digital-to-Analog Converter (DAC)

A DAC does the reverse of an ADC. It converts digital values, usually binary, into an analog signal such as voltage, current or electric charge.

DACs are widely used for:

- **Audio processing:** converting digital audio into analog waveforms for speakers.
- **Video display:** converting digital video into analog for televisions and mobile displays.
- **Control systems:** providing analog control signals for actuators and motors.

A DAC is needed for analog output, but the conversion can add distortion. Precision design techniques keep the error small and the signal faithful.

![A 3-bit DAC with a 3.3 V reference and the zero-order hold output signal](/images/exp6/dac.png)

*Figure 7: Digital-to-analog conversion*

### The AnalogIn class

The `AnalogIn` class gives access to the analog input pins.

- `AnalogIn::AnalogIn(PinName pin)`: initializes the analog input pin.
- `float read()`: reads the voltage on the pin as a value between 0.0 and 1.0. 0.0 is 0 V and 1.0 is the reference voltage.
- `unsigned short read_u16()`: returns a value between 0 and 65535 (16-bit resolution).
- `void set_reference_voltage(float vref)`: sets the reference voltage. The default is the system supply voltage.
- `int read_u8()`: reads the pin as an 8-bit value (0 to 255). This function is listed in the original manual, but the Mbed OS `AnalogIn` class has no `read_u8()`; use `read_u16()` instead.

Example of using the `AnalogIn` class:

<<< @/snippets/exp6/analogin-example.cpp{cpp}

For more detail and examples, see the [Mbed OS I/O APIs documentation](https://os.mbed.com/docs/mbed-os/v6.16/apis/i-o-apis.html).

### Timers and interrupts

Embedded systems often need precise timing and an immediate response to critical events. For example, a car must react at once to a crash sensor to deploy an airbag.

#### Interrupts

An interrupt makes the microprocessor stop what it is doing and jump to a high-priority task. The task is triggered by an external or internal event. This makes the system more responsive and efficient.

An Interrupt Service Routine (ISR) can run on:

- Timed events, such as periodic sensor readings.
- External hardware events, such as button presses or communication requests.

| Function | Usage |
| --- | --- |
| `InterruptIn` | Create an `InterruptIn` connected to the specified pin |
| `rise` | Attach a function to call when a rising edge occurs on the input |
| `fall` | Attach a function to call when a falling edge occurs on the input |
| `mode` | Set the input pin mode |

*Table 1: Functions and usage for the InterruptIn class*

#### Timers

The timer interface measures time intervals and runs scheduled tasks. Timers work in the microsecond to second range, so they suit precise timing.

The mbed platform uses timers in three ways:

- `Timer`: simple timing operations.
- `Timeout`: calls a function once after a delay.
- `Ticker`: calls a function repeatedly at a fixed interval.

The mbed also has a Real-Time Clock that tracks the current time of day and date.

The `Timer` handles basic timing of short durations. You can create, start, stop and read it.

| Function | Usage |
| --- | --- |
| `start` | Begin the timer |
| `stop` | Halt the timer |
| `reset` | Set the timer back to 0 |
| `read` | Return the elapsed time in seconds |
| `read_ms` | Return the elapsed time in milliseconds |
| `read_us` | Return the elapsed time in microseconds |

*Table 2: Functions and their usage for the mbed Timer*

#### Hardware interrupts

A hardware interrupt lets the microprocessor respond to a physical event while it runs its main tasks. For example, the microcontroller can watch an external signal, such as a sensor, and run a function when the signal changes.

#### Scheduled programming

When you schedule tasks, make sure that:

- Tasks do not run longer than the time they are given.
- High-priority interrupts are handled efficiently, to avoid slowing the system.
- The system stays synchronized without overloading the processor.

For example, a task that runs every 1 ms must finish within 1 ms to keep the system stable.

### Configure Mbed Studio

Before you start, configure Mbed Studio as described in [Mbed Studio](/setup/mbed#_2-configure-mbed-studio): set the target to **mbed LPC1768**, then create a new **empty Mbed OS program** under **MBED OS 5**.

## Procedure

### Part 1: Creating your first program

This part blinks an LED. The program controls `LED1`, one of the four LEDs on the mbed board (`LED1`, `LED2`, `LED3` and `LED4`).

<<< @/snippets/exp6/blink.cpp{cpp}

1. Write the code in the `main.cpp` file.
2. Click **Build** to compile and generate a binary file.
3. Save the binary to the **MBED** drive.
4. Reset the board. The LED starts blinking.

::: info
`wait()` is not very accurate. Use `wait_us()` for better precision.
:::

**Task:** Modify the program to turn on each of the four LEDs (`LED1`, `LED2`, `LED3` and `LED4`) one after another for 0.2 seconds.

<Checklist id="part1" title="Part 1 checklist">

- Does `LED1` blink every 0.5 seconds after you reset the board?
- Can you build the program and copy the binary to the **MBED** drive?
- Do the four LEDs light one after another in your modified program?

</Checklist>

### Part 2: Serial communication via USB with LCD

This part sends text over USB serial and writes to the LCD. The program prints a message to the PC at 115200 baud. When it receives the character `0`, it writes a message on the LCD.

| LCD signal | Board pin |
| --- | --- |
| RS | `p28` |
| E | `p27` |
| D4 | `p26` |
| D5 | `p25` |
| D6 | `p24` |
| D7 | `p23` |

<<< @/snippets/exp6/serial-lcd.cpp{cpp}

1. Import the **TextLCD** library, as described in [Mbed Studio](/setup/mbed#_3-import-the-textlcd-library).
2. Open `main.cpp` and enter the code above.
3. Compile the code.
4. Copy the generated binary file to the **MBED** drive.
5. Configure Tera Term, as described in [Mbed Studio](/setup/mbed#_4-configure-tera-term): the connection, the terminal settings and the serial port at 115200 baud.
6. Reset the board. Type `0` in Tera Term.

<Checklist id="part2" title="Part 2 checklist">

- Does Tera Term show "Hello World!" after you reset the board?
- Does the LCD show your message after you type `0`?
- Does Tera Term detect the serial port?

</Checklist>

### Part 3: Reading an analog input

This part reads a potentiometer connected to pin `p19` of the mbed LPC1768 and shows the value on the four onboard LEDs. The program maps the input voltage to 10 output states. Each state lights a different combination of LEDs.

| Component pin | Board pin |
| --- | --- |
| Potentiometer 1 output | `p19` |

<<< @/snippets/exp6/analog-leds.cpp{cpp}

**Remark:** The analog input should be between 0.1 and 1.0 only. `read()` returns a fraction of the reference voltage.

<Checklist id="part3" title="Part 3 checklist">

- Does the LED pattern change as you turn the potentiometer?
- Does the pattern follow the value ranges in the code?

</Checklist>

### Part 4: Using the PwmOut interface

The `PwmOut` interface controls the frequency and duty cycle of a PWM signal. Here it adjusts the brightness of `LED1`. The program raises the brightness step by step and resets it when it reaches full brightness. The LCD shows the current duty cycle.

<<< @/snippets/exp6/pwm-lcd.cpp{cpp}

<Checklist id="part4" title="Part 4 checklist">

- Does `LED1` get brighter in steps?
- Does the LCD show the current value, such as 0.10, 0.20 and so on?
- Does the brightness return to zero after it reaches 1.0?

</Checklist>

### Part 5: Using the Timeout interface

The `Timeout` interface sets up an interrupt that calls a function after a delay. This program uses a `Timeout` to invert `LED2` after 2 seconds. `LED1` blinks in the main loop meanwhile.

<<< @/snippets/exp6/timeout.cpp{cpp}

<Checklist id="part5" title="Part 5 checklist">

- Does `LED1` keep blinking while the program waits?
- Does `LED2` change state after 2 seconds, and only once?

</Checklist>

### Part 6: Using the Ticker interface

The `Ticker` interface sets up a recurring interrupt that calls a function at a fixed rate. This program inverts `LED2` every 2 seconds.

<<< @/snippets/exp6/ticker.cpp{cpp}

<Checklist id="part6" title="Part 6 checklist">

- Does `LED2` change state every 2 seconds?
- Can you explain the difference between `Timeout` and `Ticker`?

</Checklist>

### Part 7: External interrupts on the mbed

The `InterruptIn` library detects and responds to external interrupts. This program toggles `LED1` whenever a digital push button on pin `p5` is pressed.

| Component pin | Board pin |
| --- | --- |
| Push button (SW1) | `p5` |

<<< @/snippets/exp6/interrupt.cpp{cpp}

**Question:** The code above needs a modification to work. What changes are required?

<Checklist id="part7" title="Part 7 checklist">

- Did you find why the original program does not work?
- Does `LED1` toggle each time you press the push button after your fix?

</Checklist>
