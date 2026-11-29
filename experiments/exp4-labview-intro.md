---
title: Introduction to LabVIEW
short: Introduction to LabVIEW
description: Build four LabVIEW VIs (an alarm system, a liquid store system, a five-LED toggle and a pair of time-domain filters) from front panels and block diagrams.
part: "LabVIEW Module"
outline: deep
---

# Introduction to LabVIEW

LabVIEW (Laboratory Virtual Instrument Engineering Workbench) is a graphical programming environment. You build programs from graphical blocks instead of text. It is used in science, education and industry. In this experiment you write four programs to learn the basics.

## Objectives

- Use LabVIEW to design and implement a graphical control system.
- Practise virtual instrumentation, data acquisition and real-time monitoring.
- Build interactive systems from a front panel and a block diagram.

## Tools required

| Item | Notes |
| --- | --- |
| LabVIEW | See [LabVIEW and LINX](/setup/labview) to install it. |

## Background

### What is a VI?

A LabVIEW program is a **VI** (virtual instrument). Each VI has two windows.

| Window | What it holds |
| --- | --- |
| Front panel | The user interface: controls (inputs) and indicators (outputs). |
| Block diagram | The program: blocks (nodes) joined by wires. |

To find any control or function, right-click on the front panel or the block diagram and use the search box.

### Palettes used in this experiment

| Item | Where to find it |
| --- | --- |
| While Loop | Functions palette, **Express**, **Exec Control** |
| LED | Controls palette, **Express**, **LEDs** |
| Numeric control | Controls palette, **Express**, **Num Ctrls** |
| Multiply | Functions palette, **Mathematics**, **Numeric** |
| Comparison | Functions palette, **Express**, **Arithmetic & Comparison** |
| Filter | Functions palette, **Express**, **Signal Analysis**, **Filter** |

## Procedure

### Part 1: Designing a simple alarm system

Design a control system with these specifications.

- The system has two inputs: pressure and temperature.
- The alarm is triggered when the temperature exceeds 100 °C or the pressure exceeds 15 kPa.
- The transducers have these transfer functions:

| Input | Transducer | Alarm limit | Voltage at the limit |
| --- | --- | --- | --- |
| Temperature | 3.2 mV per °C | 100 °C | 0.32 V |
| Pressure | 0.3 V per kPa | 15 kPa | 4.5 V |

Before you open LabVIEW, sketch a simple design and list the components you need. Then build the VI. Figure 1 is the front panel and Figure 2 is the block diagram.

![Front panel of the alarm system: two numeric controls and an alarm LED](/images/exp4/alarm-front-panel.png)

*Figure 1: Simple Alarm System VI front panel.*

![Block diagram of the alarm system](/images/exp4/alarm-block-diagram.png)

*Figure 2: Simple Alarm System VI block diagram.*

The block diagram is one While Loop. Everything inside the loop updates while the VI runs.

1. In the block diagram, add a While Loop: **Functions**, **Express**, **Exec Control**, **While Loop**. Drag it out to a suitable size. A **stop** button appears on the front panel and lets the user end the VI.
2. On the front panel, add an LED and rename it `alarm`: **Controls**, **Express**, **LEDs**.
3. Add two numeric controls and rename them `Temperature` and `pressure`: **Controls**, **Express**, **Num Ctrls**. Resize them as needed. The front panel should now look like Figure 1.
4. On the block diagram, drag all the new blocks into the While Loop.
5. Add two **Multiply** functions: **Functions**, **Mathematics**, **Numeric**. Wire `Temperature` to the first and `pressure` to the second. Right-click the other input of each and choose **Create**, **Constant**. Set the constants to `0.0032` (temperature) and `0.3` (pressure).
6. Add two **Greater?** comparisons: **Functions**, **Express**, **Arithmetic & Comparison**. Wire each Multiply output to the first input of one comparison. Create a constant on the other input: `0.32` for temperature and `4.5` for pressure.
7. Add an **Or** function. Wire both comparison outputs into it, then wire its output to the `alarm` LED.
8. Wire the `stop` button to the loop's conditional terminal.
9. Run the VI. Enter `101` for temperature, or `16` for pressure, and check that the alarm LED lights. With `101` and `14`, as in Figure 1, the alarm is on because the temperature is over the limit.

<Checklist id="part1" title="Part 1 checklist">

- Does the alarm LED light when the temperature is above 100 °C?
- Does the alarm LED light when the pressure is above 15 kPa?
- Does the alarm LED stay off when both values are below their limits?

</Checklist>

### Part 2: Simple liquid store system

Design a liquid store system in LabVIEW.

| Inputs | Outputs |
| --- | --- |
| Volume of the liquid | LED indicator |
| Temperature of the liquid | Screen display |
| Two enable signals: LED enable and Temperature enable | |

The system follows these rules.

- If the volume exceeds 6 liters and the LED enable is on, the LED turns red.
- If the temperature exceeds 60 °C and the Temperature enable is on, the screen displays "The temperature of the liquid is high".

The front panel should look like Figures 3 and 4. It has two toggle switches (`volume enable` and `Temperature enable`), two numeric controls (`Volume` and `Temperature`), a `Tank` indicator (scale 0 to 10), a `Thermometer` indicator (scale 0 to 100) and the `led`.

1. Add a While Loop and its stop button, as in Part 1.
2. On the front panel, add the two toggle switches and the two numeric controls. Rename them as in the figures.
3. Add a Tank indicator and a Thermometer indicator. Wire the Volume control to the Tank and the Temperature control to the Thermometer.
4. Add an LED named `led`. Set its **On** colour to red.
5. On the block diagram, build the logic for the two rules. The manual shows only the front panel and leaves the block diagram to you. The steps below are one suggested way to do it.
    - Compare `Volume` with a constant `6` using **Greater?**. Combine the result with the `volume enable` switch using **And**, and wire the output to `led`.
    - Compare `Temperature` with a constant `60` using **Greater?**. Combine the result with the `Temperature enable` switch using **And**.
    - Wire that result to a **Case Structure**. In the **True** case, place a **One Button Dialog** (**Programming**, **Dialog & User Interface**) with the message `The temperature of the liquid is high`. Leave the **False** case empty.
6. Run the VI and test both rules, as in Figures 3 and 4.

![Front panel with volume 7 and the volume enable switch on, so the LED is on](/images/exp4/liquid-volume-check.png)

*Figure 3: Front panel of the system (volume check).*

![Front panel with temperature 61 and the dialog "The temperature of the liquid is high"](/images/exp4/liquid-temperature-check.png)

*Figure 4: Front panel of the system (temperature check).*

<Checklist id="part2" title="Part 2 checklist">

- Does the LED turn red when the volume is above 6 and the volume enable switch is on?
- Does the LED stay off when the volume enable switch is off?
- Does the dialog appear when the temperature is above 60 and the temperature enable switch is on?

</Checklist>

### Part 3: Five-LED toggle control system

Design a VI that toggles five LEDs between two states:

- all five False (off), and
- all five True (on).

The LEDs start off, then turn on, and keep toggling. The user sets how long they stay on and how long they stay off.

Requirements:

| Item | Requirement |
| --- | --- |
| LED pattern | Toggle between `[False, False, False, False, False]` and `[True, True, True, True, True]`. |
| ON delay | Numeric control that sets the ON duration. |
| OFF delay | Numeric control that sets the OFF duration. |
| User interface | Boolean indicators for the LEDs, numeric controls for the delays and a STOP button. |

Implementation:

- A While Loop runs the system continuously.
- A Boolean array holds the LED pattern, and the **Wait (ms)** function creates the delays.
- Shift registers carry the state from one iteration to the next.

Figure 5 shows the LEDs off at the start. Figure 6 shows them on after the first toggle.

![Front panel and block diagram with all five LEDs off](/images/exp4/leds-off.png)

*Figure 5: All LEDs are off initially.*

![Front panel and block diagram with all five LEDs on](/images/exp4/leds-on.png)

*Figure 6: All LEDs turn on after initialization.*

1. On the front panel, add two numeric controls named `on delay` and `off delay`. Set them to `3000` and `2000` (milliseconds). Add a **Boolean array** indicator named `Array` and put five round LEDs in it. Add a STOP button.
2. On the block diagram, add a While Loop.
3. Add two shift registers to the loop. Right-click the loop border and choose **Add Shift Register** (twice).
4. First shift register, for the state: wire a Boolean constant `F` to its left terminal. Inside the loop, wire it to a **Not** function and wire the **Not** output to the right terminal. Also wire it to the selector of a **Case Structure**.
5. In the **True** case of the Case Structure, wire `on delay` to a **Wait (ms)** function, as in the figures. The figures do not show the **False** case; a suggested way to build it is the same, with `off delay` wired to a second **Wait (ms)**.
6. Second shift register, for the LED pattern: wire a Boolean array constant with five `F` elements to its left terminal. Inside the loop, wire it to a **Not** function and wire the **Not** output to the right terminal. Branch the wire to the `Array` indicator.
7. Wire the STOP button to the loop's conditional terminal.
8. Run the VI. The LEDs start off, then switch to on, and keep toggling with the delays you set.

<Checklist id="part3" title="Part 3 checklist">

- Do all five LEDs start off and then turn on together?
- Does changing `on delay` change how long the LEDs stay on?
- Does changing `off delay` change how long the LEDs stay off?

</Checklist>

### Part 4: Lowpass and highpass filters in the time domain

Build a VI that filters a simulated signal with a lowpass filter and a highpass filter, and analyse the results. Figure 7 is the front panel and Figure 8 is the block diagram.

![Front panel with three graphs and four sliders](/images/exp4/filters-front-panel.png)

*Figure 7: Lowpass and highpass filters VI front panel.*

![Block diagram with Simulate Signal feeding two Filter blocks](/images/exp4/filters-block-diagram.png)

*Figure 8: Lowpass and highpass filters VI block diagram.*

The front panel has these controls and indicators.

| Name | Type | Range or default in the figure |
| --- | --- | --- |
| Input Signal Freq | Slider | 0 to 1000, set to 20 |
| Input Signal Amplitude | Slider | 0 to 100, set to 5 |
| Cut-Off Freq "LowPass" | Slider | 0 to 1000, set to 20 |
| Cut-Off Freq "Highpass" | Slider | 0 to 1000, set to 100 |
| Input Signal, Lowpass, Highpass | Waveform graphs | Time 0 to 0.1 s, amplitude -1 to 1 |
| STOP | Button | Ends the VI |

1. Add the four sliders, the three waveform graphs and the STOP button to the front panel, and name them as in Figure 7.
2. On the block diagram, add a While Loop around the program. Add a **Simulate Signal** block inside it. Its signal type is a sine wave.
3. Right-click **Simulate Signal**, choose **Properties** and add noise to the signal.
4. Wire `Input Signal Freq` and `Input Signal Amplitude` to the frequency and amplitude inputs of **Simulate Signal**.
5. Wire the output of **Simulate Signal** to the `Input Signal` graph and to the **Signal** input of two **Filter** blocks. Find them in **Functions**, **Express**, **Signal Analysis**, **Filter**.
6. Configure one **Filter** as a lowpass filter and the other as a highpass filter.
7. Wire `Cut-Off Freq "LowPass"` to the lowpass filter and `Cut-Off Freq "Highpass"` to the highpass filter.
8. Wire each **Filtered Signal** output to its graph (`Lowpass` and `Highpass`).
9. Wire the STOP button to the loop's conditional terminal. Run the VI.

#### Lowpass filter analysis

1. Set the cutoff frequency lower than the signal frequency.
2. Run the experiment in two scenarios: with noise and without noise.
3. Analyse and explain the result in your report.

#### Highpass filter analysis

1. Set the cutoff frequency higher than the signal frequency.
2. Run the experiment in two scenarios: with noise and without noise.
3. Analyse and explain the result in your report.

<Checklist id="part4" title="Part 4 checklist">

- Do you see the input signal in the `Input Signal` graph?
- Can you see the effect of the noise on the lowpass output?
- Can you see the effect of the noise on the highpass output?

</Checklist>

## To-dos

- Part 4: for the lowpass and the highpass filter, run with and without noise, and analyse and explain the results in your report.
