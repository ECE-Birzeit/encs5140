---
title: UART Protocol and Its Applications
short: UART
description: Send serial data between an Arduino and a PC and between two Arduinos, view the bits on the Serial Plotter, and switch an LED with a push button on another board.
part: "Arduino Module"
outline: deep
---

# UART Protocol and Its Applications

This lab covers serial communication. You learn how a UART sends data, then use the Arduino `Serial` functions to talk to a PC and between two Arduino Uno boards.

## Objectives

- Learn the basic concepts of serial communication.
- Apply serial communication in practice with Arduino.

## Tools required

| Item | Notes |
| --- | --- |
| Arduino Uno boards | Two |
| Push button | |
| LED | |
| Resistors | Two: one for the LED and one for the push button circuit |
| Arduino IDE | See [Arduino IDE setup](/setup/arduino). |

## Background

### UART

UART stands for Universal Asynchronous Receiver/Transmitter. It is not a communication protocol like SPI and I2C. It is a physical circuit in a microcontroller, or a stand-alone IC. Its main purpose is to transmit and receive serial data.

In UART communication, two UARTs talk directly to each other. The transmitting UART converts parallel data from a controlling device such as a CPU into serial form and sends it to the receiving UART. The receiving UART converts the serial data back into parallel data for the receiving device. Only two wires are needed. Data flows from the Tx pin of the transmitting UART to the Rx pin of the receiving UART.

![Two UARTs with Tx connected to Rx and Rx connected to Tx](/images/exp2/uart-tx-rx.png)

UARTs transmit data asynchronously. No clock signal synchronizes the sending of bits by the transmitter with the sampling of bits by the receiver. Instead, the transmitting UART adds start and stop bits to each data packet. These bits mark the beginning and end of the packet so the receiver knows when to start reading.

When the receiving UART detects a start bit, it reads the incoming bits at a fixed rate called the baud rate. The baud rate is the speed of data transfer in bits per second (bps). Both UARTs must use about the same baud rate.

![A UART frame: start bit, 7 data bits, parity bit and stop bit](/images/exp2/uart-frame.png)

#### Start bit

The UART line is held at a high voltage level when it is not sending data. To start a transfer, the transmitting UART pulls the line from high to low for one clock cycle. When the receiving UART sees this high-to-low transition, it starts reading the bits of the data frame at the baud rate.

#### Data frame

The data frame holds the data being sent. It can be 5 to 8 bits long if a parity bit is used. If no parity bit is used, it can be 9 bits long. In most cases the least significant bit is sent first.

#### Parity

Parity describes whether a number is even or odd. The parity bit lets the receiving UART tell if any data changed during transmission. Electromagnetic radiation, mismatched baud rates and long-distance transfers can change bits.

After reading the data frame, the receiving UART counts the bits that have the value 1 and checks whether the total is even or odd.

- If the parity bit is 0 (even parity), the 1 bits in the data frame should total an even number.
- If the parity bit is 1 (odd parity), the 1 bits in the data frame should total an odd number.

When the parity bit matches the data, the UART knows the transmission was free of errors. If the parity bit is 0 and the total is odd, or the parity bit is 1 and the total is even, the UART knows that bits in the data frame changed.

#### Stop bits

To signal the end of the packet, the sending UART drives the line from low to high for one or two bit durations.

### Serial communication with Arduino (Tx, Rx)

Serial communication on pins TX and RX uses TTL logic levels (5 V or 3.3 V depending on the board).

::: warning
Do not connect these pins directly to an RS232 serial port. RS232 uses +/- 12 V and can damage your Arduino board.
:::

`Serial` is used for communication between the Arduino board and a computer or other devices. Every Arduino board has at least one serial port (also called a UART or USART): `Serial`. It uses digital pins 0 (RX) and 1 (TX) and also talks to the computer over USB. If you use these functions, you cannot also use pins 0 and 1 for digital input or output.

You can use the built-in Serial Monitor of the Arduino IDE to talk to the board. Click the Serial Monitor button in the toolbar, then select the same baud rate you passed to `begin()`.

![Arduino IDE toolbar with the Serial Monitor button](/images/exp2/serial-monitor-button.png)

The `Serial` library has many built-in functions. The main ones are below. For more, see the [Serial reference](https://docs.arduino.cc/language-reference/en/functions/communication/serial/).

#### `Serial.available()`

Returns the number of bytes (characters) available for reading from the serial port. This is data that has already arrived and is stored in the serial receive buffer.

#### `Serial.begin()`

Sets the data rate in bits per second (baud) for serial transmission. To talk to the Serial Monitor, use one of the baud rates in the menu at the bottom right of its window. You can use other rates, for example to talk over pins 0 and 1 to a component that needs a particular rate. Call it in `setup()`.

An optional second argument sets the data, parity and stop bits. The default is 8 data bits, no parity and one stop bit.

```cpp
Serial.begin(speed)
Serial.begin(speed, config)
```

- `speed`: bits per second (baud). Allowed data type: `long`. Examples: 4800, 9600, 19200.
- `config`: sets data, parity and stop bits. Valid values are in the table below.

| Parity | Valid `config` values |
| --- | --- |
| No parity | `SERIAL_5N1`, `SERIAL_6N1`, `SERIAL_7N1`, `SERIAL_8N1` (the default), `SERIAL_5N2`, `SERIAL_6N2`, `SERIAL_7N2`, `SERIAL_8N2` |
| Even parity | `SERIAL_5E1`, `SERIAL_6E1`, `SERIAL_7E1`, `SERIAL_8E1`, `SERIAL_5E2`, `SERIAL_6E2`, `SERIAL_7E2`, `SERIAL_8E2` |
| Odd parity | `SERIAL_5O1`, `SERIAL_6O1`, `SERIAL_7O1`, `SERIAL_8O1`, `SERIAL_5O2`, `SERIAL_6O2`, `SERIAL_7O2`, `SERIAL_8O2` |

### Read data

| Function | What it does | Returns |
| --- | --- | --- |
| `Serial.read()` | Reads incoming serial data. | The first byte of incoming data (`int`), or -1 if no data is available. |
| `Serial.readBytes(buffer, length)` | Reads characters from the serial port into a buffer. It stops when `length` bytes are read or it times out. | The number of bytes placed in the buffer (`size_t`). |
| `Serial.readString()` | Reads characters from the serial buffer into a `String`. It stops when it times out. | A `String` read from the serial buffer. |
| `Serial.parseInt()` | Looks for the next valid integer in the incoming serial data. | The integer. |
| `Serial.parseFloat()` | Returns the first valid floating-point number from the serial buffer. It stops at the first character that is not part of a floating-point number. | The number. |

### Write data

| Function | What it does |
| --- | --- |
| `Serial.print()` | Prints data to the serial port as human-readable ASCII text. It has many forms. Numbers are printed as one ASCII character per digit. Floats are printed as ASCII digits, with two decimal places by default. Bytes are sent as a single character. Characters and strings are sent as they are. |
| `Serial.write()` | Writes binary data to the serial port, as a byte or a series of bytes. To send the characters that represent the digits of a number, use `Serial.print()` instead. |

## Procedure

The parts below are different uses of serial communication between two devices.

### Part 1: Basic communication between Arduino and PC

This part sends a simple message ("Hello World!") between the PC and the Arduino, so you become familiar with the connections and the setup. The sketch receives data from the PC and writes it back to the serial port.

![An Arduino connected to a PC with a USB cable](/images/exp2/pc-arduino.png)

<<< @/snippets/exp2/echo.ino{cpp}

1. Connect the Arduino to the PC with the USB cable.
2. Upload the sketch.
3. Open the Serial Monitor.
4. Type a value in the box at the top, then press **Send** or <kbd>Enter</kbd>. The Arduino sends the value back and it appears in the window below.

![Serial Monitor: type in the box, press Send, and the value is echoed back](/images/exp2/echo-monitor.png)

<Checklist id="part1" title="Part 1 checklist">

- Does the text you send come back in the Serial Monitor?
- Is the Serial Monitor baud rate set to 9600, the same as `Serial.begin()`?

</Checklist>

### Part 2: Basic communication between two Arduinos

This part sends "Hello World!" from one Arduino to another. Each Arduino needs its own sketch.

The sender sends "Hello World!" to the receiver. It sets up the serial port (baud rate, stop bits and so on) and then sends.

<<< @/snippets/exp2/hello-sender.ino{cpp}

The receiver reads the data and shows it. It sets up the serial port in the same way and then reads.

<<< @/snippets/exp2/hello-receiver.ino{cpp}

| Sender (Arduino 1) | Receiver (Arduino 2) |
| --- | --- |
| TX (pin 1) | RX (pin 0) |
| RX (pin 0) | TX (pin 1) |
| GND | GND |

Connect TX of the first Arduino to RX of the second one and the other way round (TX1 to RX2 and RX1 to TX2). The ground must be common to both boards.

![Two Arduino Uno boards with TX and RX crossed and a common ground](/images/exp2/two-uno-wiring.png)

1. Upload the sender sketch to the first Arduino and the receiver sketch to the second one.
2. Open the Serial Monitor on the receiver and watch the printed data.

::: tip
If the upload shows an error, disconnect the wires between the two Arduinos and upload again. Pins 0 and 1 are also used by the USB serial line.
:::

<Checklist id="part2" title="Part 2 checklist">

- Does the receiver's Serial Monitor print "Hello World!"?
- Did you cross TX and RX, and join the grounds?

</Checklist>

### Part 3: Visualizing serial communication with the Serial Plotter

This part shows how serial data is sent as start, data, parity and stop bits. You use the Serial Plotter in the Arduino IDE.

The sender sends one character. Its baud rate is very small (for example 300) and it waits between characters.

<<< @/snippets/exp2/plot-sender.ino{cpp}

The receiver reads the line with `digitalRead()` on a digital pin and plots the signal as bits. It uses a high baud rate so it can capture the bits.

<<< @/snippets/exp2/plot-receiver.ino{cpp}

| Component pin | Board pin |
| --- | --- |
| Sender TX (pin 1) | Receiver pin 7 |
| Sender GND | Receiver GND |

![Two Arduino Uno boards: sender TX to receiver pin 7 and a common ground](/images/exp2/plotter-wiring.png)

1. Upload the sender sketch to the transmitter Arduino and the receiver sketch to the receiver Arduino.
2. On the receiver, open the Serial Plotter from **Tools**, then **Serial Plotter**.
3. Observe the bits that the receiver captures.

<Checklist id="part3" title="Part 3 checklist">

- Does the plot show the line idle high, then a start bit going low?
- Can you pick out the bits of 'A' (41H) in the plot?

</Checklist>

### Part 4: Push button and LED using two Arduinos

Arduino 1 has a push button. When you push it, Arduino 1 sends the value 1 to Arduino 2. Arduino 2 turns an LED on when it reads a 1.

Sender: Arduino 1 sends 1 to Arduino 2 whenever the push button is pushed. If the button is not pushed, nothing is sent.

<<< @/snippets/exp2/button-sender.ino{cpp}

Receiver: Arduino 2 receives 1 from Arduino 1 whenever the push button is pushed. In this case it must turn the LED on.

<<< @/snippets/exp2/led-receiver.ino{cpp}

| Component pin | Board pin |
| --- | --- |
| Push button, one side | 5V (Arduino 1) |
| Push button, other side | Pin 7 (Arduino 1) |
| Resistor, between the button and pin 7 | GND (Arduino 1) |
| LED anode, through a resistor | Pin 7 (Arduino 2) |
| LED cathode | GND (Arduino 2) |

![Arduino 1: push button on pin 7 with a resistor to ground](/images/exp2/button-circuit.png)

![Arduino 2: LED with a resistor on pin 7](/images/exp2/led-circuit.png)

Connect TX of the first Arduino to RX of the second one and the other way round (TX1 to RX2 and RX1 to TX2). The ground must be common to both boards.

1. Complete the `TODO` lines in both sketches.
2. Upload the sender sketch to Arduino 1 and the receiver sketch to Arduino 2.
3. Open the Serial Monitor on the receiver and observe the printed data.

<Checklist id="part4" title="Part 4 checklist">

- Does the LED turn on when you push the button?
- Does the LED stay off when you do not push it?
- Did you set both boards to 9600 baud?

</Checklist>
