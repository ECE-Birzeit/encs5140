---
title: "Board Pinouts"
short: "Board Pinouts"
order: 0
outline: deep
description: "Header pinouts of every board in the lab (Arduino Uno, mbed LPC1768, Raspberry Pi, ESP32 DevKit), what each board already wires to its pins, and which pins each experiment uses."
---

# Board Pinouts

One page to check before you wire anything. Each board has a top and a bottom view of its headers, a table of what the board already connects to its pins, and the pins every experiment uses. The **Pinout** button on every experiment page opens the same drawings over the page.

Click a drawing to open it full size.

## Arduino Uno

The Arduino Uno R3 is used in Experiments 1, 2, 3 and 5. The headers are the digital header (D0 to D13, GND, AREF, SDA, SCL), the power header (IOREF, RESET, 3.3V, 5V, GND, GND, VIN) and the analog header (A0 to A5). A tilde (~) marks the six PWM pins. D2 and D3 are the external interrupt pins, D0 and D1 are the USB serial pins, and A4 and A5 are SDA and SCL.

[![Arduino Uno pinout, top view](/images/pinout/uno-top.svg)](/images/pinout/uno-top.svg){target="_blank"}

[![Arduino Uno pinout, bottom view](/images/pinout/uno-bottom.svg)](/images/pinout/uno-bottom.svg){target="_blank"}

### Wired on the board

| Part | Pins | Note |
| --- | --- | --- |
| LED L (the on-board LED) | D13 (PB5) | Active high. It blinks with the Blink example and needs no wiring ([Experiment 1](/experiments/exp1-arduino-intro), [Experiment 5](/experiments/exp5-labview-linx)). D13 is also SPI SCK. |
| USB serial (UART) | D0 (RX), D1 (TX) | Shared with the USB link to the computer. Unplug wires from D0 and D1 when you upload a sketch ([Experiment 2](/experiments/exp2-uart)). Serial Monitor and LINX use this link. |
| TX and RX LEDs | None on the headers | They blink with the USB serial traffic. |
| Reset button | RESET | Pulling RESET low restarts the sketch. |
| I2C | A4 (SDA), A5 (SCL) | Also repeated on the two header pins next to AREF ([Experiment 3](/experiments/exp3-i2c)). |

::: danger Pin limits
GPIOs are 5 V. Arduino's pinout figure gives a maximum of 20 mA per I/O pin and 50 mA from the 3.3V pin. VIN takes 7 to 12 V from a supply.
:::

### Pins used in each experiment

| Experiment | Signal | Pins |
| --- | --- | --- |
| [1. Arduino introduction](/experiments/exp1-arduino-intro) | LDR divider, LED by PWM | A0 (LDR and 10 kΩ divider), D11 (LED, PWM), 5V, GND |
| | Push button, external interrupt | D2 (INT0) |
| | Blink | D13 (on-board LED L) |
| [2. UART](/experiments/exp2-uart) | Two Arduinos, TX to RX | D1 (TX) to D0 (RX) and D0 to D1, GND |
| | Serial plotter | Sender D1 (TX) to receiver D7, GND |
| | Button and LED between boards | D7 on both boards, 5V, GND |
| [3. I2C](/experiments/exp3-i2c) | LCD with I2C backpack | A4 (SDA), A5 (SCL), 5V, GND |
| | LM75B temperature sensor | A4 (SDA), A5 (SCL), 5V, GND |
| | Master and slave Arduinos | A4 to A4, A5 to A5, GND |
| | Potentiometer on the slave | A0 |
| [5. LabVIEW and LINX](/experiments/exp5-labview-linx) | Built-in LED | D13 |
| | LDR divider and LED | One analog pin (A0 to A5) and one digital pin, set on the front panel |
| | HC-SR04, potentiometer, LED | Trig (digital out), Echo (digital in), potentiometer on an analog pin, LED on a PWM (~) pin, set on the front panel |

Source: Arduino UNO R3 datasheet and full pinout (product A000066), [docs.arduino.cc/hardware/uno-rev3](https://docs.arduino.cc/hardware/uno-rev3/). Drawn by `python3 scripts/draw-pinout-uno.py`.

## mbed LPC1768

The mbed LPC1768 module sits on the BZU didactic board and is used in [Experiment 6](/experiments/exp6-mbed). Its 40 pins are on a 0.1 inch pitch: pins 1 to 20 run down the left edge and pins 40 to 21 up the right edge, with the USB connector at the top.

### Top view (component side)

[![mbed LPC1768 pinout, top view](/images/pinout/mbed-top.svg)](/images/pinout/mbed-top.svg){target="_blank"}

### Bottom view (pin side)

The module is flipped left-to-right: pins 40 to 21 are on the left, pins 1 to 20 on the right.

[![mbed LPC1768 pinout, bottom view](/images/pinout/mbed-bottom.svg)](/images/pinout/mbed-bottom.svg){target="_blank"}

<small>Click a drawing to open it full size. The pin names and functions follow Figure 1 of Experiment 6. The module outline is schematic. Drawn by `python3 scripts/draw-pinout-mbed.py`.</small>

### Wired on the board

On the didactic board the module's pins already connect to these parts (from the board schematic in Experiment 6). Check this table before you add a wire.

| Part | mbed pins | Note |
| --- | --- | --- |
| Push buttons SW1, SW2, SW3 | `p5`, `p6`, `p7` | Experiment 6 uses SW1 on `p5` with `InterruptIn`. |
| Potentiometers POT 1, POT 2 | `p19`, `p20` | `AnalogIn`. Experiment 6 reads POT 1 on `p19`. |
| 2 x 16 LCD | `p28` RS, `p27` E, `p26` D4, `p25` D5, `p24` D6, `p23` D7 | Used with the `TextLCD` library. These pins lose their serial, I2C and PWM roles. |
| BNC analog input A_IN | `p16` | Through R10 and the clamp diodes D2 and D3. |
| C_IN input | `p17` | Through R_IN. |
| Analog output A_OUT (filtered or not) | `p18` | The only `AnalogOut` pin. |
| I2C connector | `p9` SDA, `p10` SCL | With 10 k pull-ups R4 and R5. |
| LMD18200 motor driver | `p21` PWM, `p11` DIR, `p12` BRAKE, `p8` FLAG, `p15` current sense | `p15` goes through R7 and C8. |
| Quadrature encoder connector | `p13` SA, `p14` SB | With 10 k pull-ups R17 and R18 and series resistors R19 and R20. |
| Connector "TOP" | `p22` | Through R3 (100 ohm). |
| RJ45 Ethernet port | `RD-`, `RD+`, `TD-`, `TD+` | The RJ45's two LEDs are driven from `p29` and `p30` through R1 and R2. |
| USB-A host port | `D-`, `D+` | With 15 k pull-downs R22 and R23. |
| Power | `VIN` from the 5 V regulator, `VU` to the 5 V source selector, `VOUT` to the 3.3 V rail | The selector chooses USB or the external supply. |
| Four user LEDs | `LED1` to `LED4` | On the module itself, not on the headers (LPC1768 P1.18, P1.20, P1.21, P1.23). |

::: warning IF- and IF+
The two pins marked IF- and IF+ are reserved for the module's interface chip. Leave them unconnected.
:::

### Pins used in each experiment

| Experiment | Signal | Pins |
| --- | --- | --- |
| [6. Mbed](/experiments/exp6-mbed) | Part 1, 4 to 6: LEDs, `PwmOut` on LED1 | `LED1` to `LED4` (on the module) |
| [6. Mbed](/experiments/exp6-mbed) | Part 2: serial and LCD | `USBTX`, `USBRX` (USB, no wiring); `p28`, `p27`, `p26`, `p25`, `p24`, `p23` |
| [6. Mbed](/experiments/exp6-mbed) | Part 3: potentiometer 1 | `p19` |
| [6. Mbed](/experiments/exp6-mbed) | Part 7: push button SW1 | `p5` |

Source: Experiment 6's Figure 1 (mbed pinout) and Figure 3 (didactic board schematic); the mbed LPC1768 target's `PinNames.h` in Arm's archived [mbed-os](https://github.com/ARMmbed/mbed-os/blob/mbed-os-5.15/targets/TARGET_NXP/TARGET_LPC176X/TARGET_MBED_LPC1768/PinNames.h); NXP's LPC176x user manual UM10360.

## Raspberry Pi

[Experiment 7](/experiments/exp7-raspberry-pi) uses the Raspberry Pi 2 Model B (same board layout and 40-pin header as the B+). Its programs call `GPIO.setmode(GPIO.BOARD)`, so the pin numbers in the code are the **physical pin numbers** (the circles in the drawings), not the BCM GPIO names.

[![Raspberry Pi 40-pin GPIO header pinout, top view](/images/pinout/raspberry-pi-top.svg)](/images/pinout/raspberry-pi-top.svg){target="_blank"}

[![Raspberry Pi 40-pin GPIO header pinout, bottom view](/images/pinout/raspberry-pi-bottom.svg)](/images/pinout/raspberry-pi-bottom.svg){target="_blank"}

### Wired on the board

The header pins connect to nothing else on the board, except these:

| Part | Pins | Note |
| --- | --- | --- |
| Power | 1 and 17 (3V3); 2 and 4 (5V) | 5 V is the USB supply. Never connect a 5 V pin to a GPIO pin. |
| Ground | 6, 9, 14, 20, 25, 30, 34, 39 | Any of them works as GND. |
| I2C1 | 3 (GPIO2, SDA), 5 (GPIO3, SCL) | Fixed 1.8 kΩ pull-ups to 3.3 V on the board. |
| UART | 8 (GPIO14, TXD), 10 (GPIO15, RXD) | Serial console by default. |
| SPI0 | 19 (MOSI), 21 (MISO), 23 (SCLK), 24 (CE0), 26 (CE1) | |
| ID EEPROM | 27 (ID_SD), 28 (ID_SC) | Used to identify HATs. **Do not use.** |

GPIO pins are 3.3 V and are **not** 5 V tolerant.

### Pins used in each experiment

| Experiment | Signal | Physical pin (BCM name) |
| --- | --- | --- |
| [7. Raspberry Pi](/experiments/exp7-raspberry-pi), Part 1 | PIR VCC | 1 (3V3) |
| | PIR GND | 6 (GND) |
| | PIR output (`GPIO.IN`) | 23 (GPIO11) |
| | LED through 300 Ω (`GPIO.OUT`) | 11 (GPIO17) |
| [7. Raspberry Pi](/experiments/exp7-raspberry-pi), Part 2 | LDR and 1 µF capacitor (`RC_PIN`) | 38 (GPIO20) |
| | LDR second leg | 3V3 |
| | Capacitor second leg | GND |
| [7. Raspberry Pi](/experiments/exp7-raspberry-pi), Part 3 | PIR and LED as in Part 1; webcam on USB | 23, 11 |
| [7. Raspberry Pi](/experiments/exp7-raspberry-pi), Part 5 | Arduino over USB serial | none (`/dev/ttyACM0`) |

Source: Raspberry Pi documentation, [40-pin GPIO header](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html), and the [Raspberry Pi 3 Model B+ mechanical drawing](https://datasheets.raspberrypi.com/rpi3/raspberry-pi-3-b-plus-mechanical-drawing.pdf) (same outline and header position as the Pi 2 Model B and B+).

## ESP32 DevKit

The 38-pin ESP32-WROOM-32 DevKit is used in [Experiment 8](/experiments/exp8-freertos-esp32) and in the course project ([ESP32 and Blynk](/setup/blynk)). It has two 19-pin headers, **J2** on the left and **J3** on the right, with pin 1 of both at the antenna end and the USB connector at the other end. In the bottom view the board is flipped left-to-right, so J3 is on the left.

### Top view (component side)

[![ESP32 DevKit pinout, top view](/images/pinout/esp32-top.svg)](/images/pinout/esp32-top.svg){target="_blank"}

### Bottom view (solder side)

[![ESP32 DevKit pinout, bottom view](/images/pinout/esp32-bottom.svg)](/images/pinout/esp32-bottom.svg){target="_blank"}

<small>Click a drawing to open it full size, or download the [top view](/images/pinout/esp32-top.svg){target="_self" download=""} and [bottom view](/images/pinout/esp32-bottom.svg){target="_self" download=""}. Drawn from Espressif's ESP32-DevKitC V4 header tables and dimensions drawing by `python3 scripts/draw-pinout-esp32.py`.</small>

::: danger GPIO pins are 3.3 V, not 5 V tolerant
Never connect a 5 V signal to a GPIO pin. The HC-SR04's ECHO output is 5 V: check it, or divide it down, before you connect it to the ESP32.
:::

### Wired on the board

| Part | Pins | Note |
| --- | --- | --- |
| USB serial (USB-UART chip) | GPIO1 (U0TXD), GPIO3 (U0RXD) | The Serial Monitor and the upload use them. Leave them free of other circuits. |
| BOOT button | GPIO0 | Reads LOW while pressed. Hold BOOT and press EN to enter download mode. GPIO0 is a strapping pin. |
| EN button | EN | Resets the chip. |
| User LED | GPIO2 | Only on some boards (the uPesy board in the figure, many clones). Espressif's own DevKitC V4 has just a power LED. The same pin controls it, so an LED you add on GPIO2 blinks together with it. |
| Module SPI flash | GPIO6 to GPIO11 (CLK, SD0, SD1, SD2, SD3, CMD) | Wired to the flash inside the module. **Do not use them.** |

### Pins to take care with

| Pins | Rule |
| --- | --- |
| GPIO34, 35, 36, 39 | Input only, and no internal pull-up or pull-down. Fine for analog sensors (the LDR on GPIO34, the potentiometer on GPIO35). |
| GPIO0, 2, 5, 12, 15 | Strapping pins, read at reset. GPIO0 LOW at reset starts download mode. GPIO12 HIGH at reset selects the wrong flash voltage and the board fails to boot, so keep it LOW. |
| GPIO25 to 27, 12 to 15, 0, 2, 4 (ADC2) | The ADC2 pins cannot be read while Wi-Fi is on, so they do not work for `analogRead` in the Blynk project. Use ADC1 pins (GPIO32 to 36, 39). |
| GPIO16, 17 | Free on the WROOM-32 module. They are reserved on WROVER boards. |

### Pins used in each experiment

| Experiment | Signal | Pins |
| --- | --- | --- |
| [8. FreeRTOS on the ESP32](/experiments/exp8-freertos-esp32), Part 2 | LED1, LED2 | GPIO2, GPIO15 |
| [8. FreeRTOS on the ESP32](/experiments/exp8-freertos-esp32), Part 3 | HC-SR04 TRIG, ECHO; red, yellow, green LEDs | GPIO5, GPIO18; GPIO14, GPIO12, GPIO13 |
| [8. FreeRTOS on the ESP32](/experiments/exp8-freertos-esp32), Part 4 | HC-SR04 TRIG, ECHO; button; alert LED | GPIO5, GPIO18; GPIO4; GPIO2 |
| [8. FreeRTOS on the ESP32](/experiments/exp8-freertos-esp32), Part 5 | Blink LED, PWM LED; LDR, potentiometer; button | GPIO2, GPIO15; GPIO34, GPIO35; GPIO4 |
| [Course project: ESP32 and Blynk](/setup/blynk) | LED | GPIO2 |
| [8. FreeRTOS on the ESP32](/experiments/exp8-freertos-esp32), Part 1 | Producer-consumer, Serial Monitor only | GPIO1, GPIO3 (on board, no wiring) |

::: tip GPIO12 and GPIO15 in Experiment 8
Part 3 puts the yellow LED on GPIO12 and Parts 2 and 5 put an LED on GPIO15. Both are strapping pins. An LED with a series resistor to GND is fine, but do not add a pull-up on GPIO12.
:::

Source: Espressif, [ESP32-DevKitC V4 Getting Started Guide](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/user_guide.html) (header block tables) and [dimensions drawing](https://dl.espressif.com/dl/schematics/esp32_devkitc_v4_dimensions.pdf); [ESP32-WROOM-32 datasheet](https://documentation.espressif.com/esp32-wroom-32_datasheet_en.pdf) (strapping pins).

