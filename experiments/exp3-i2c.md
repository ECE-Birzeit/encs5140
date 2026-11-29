---
title: I2C Protocol and Its Applications
short: I2C
description: Scan an I2C bus, drive an I2C LCD, pass data between two Arduinos, and read an LM75B temperature sensor.
part: "Arduino Module"
outline: deep
---

# I2C Protocol and Its Applications

I2C is a serial bus that connects many devices with only two wires. In this lab you study how the protocol works, find the address of an I2C device with a scanner sketch, show text on an I2C LCD, make two Arduinos talk to each other, and read an LM75B temperature sensor.

## Objectives

- Study serial communication between devices.
- Study the I2C protocol and understand how it works in depth.
- Apply address scanning on an I2C bus.
- Connect an LCD to the Arduino using I2C.
- Identify the functions used to display text on the LCD.
- Connect several devices that communicate over I2C.

## Tools required

| Item | Notes |
| --- | --- |
| Arduino UNO board | Two boards |
| LM75B temperature sensor | Soldered on a small board with four wires |
| LCD screen with I2C interface | 16 x 2 character display with an I2C backpack |
| Potentiometer | Connected to the slave Arduino in Part 4 |
| Connecting wires | |
| Arduino IDE | Software |
| LiquidCrystal_I2C library | Installed by hand in Part 1 |

## Background

### I2C protocol overview

A typical embedded system has one or more microcontrollers and peripheral devices such as memories, converters, I/O expanders, LCD drivers, sensors and matrix switches. The cost and complexity of connecting all these devices must be kept low. Slow devices must also be able to work with the system without slowing down fast ones.

A serial bus meets these needs. A bus is a specification of the connections, protocol, formats, addresses and procedures that set the rules on the bus. This is what the I2C (Inter-Integrated Circuit) specification defines.

I2C combines the best features of other serial protocols such as SPI and UART:

- You can connect several slaves to one master.
- You can have several masters controlling one or more slaves. This is useful when more than one microcontroller logs data to one memory card or shows text on one LCD.
- Like UART, it needs only two wires.

![Several I2C slaves and one master share the SDA and SCL lines, which are pulled up to VCC by resistors](/images/exp3/i2c-bus.png)

The two wires are:

| Line | Name | Purpose |
| --- | --- | --- |
| SDA | Serial Data | Carries data to and from the master and the slaves. |
| SCL | Serial Clock | Carries the clock signal. |

Both lines are bidirectional. Each is connected to the positive supply through a pull-up resistor, so both lines are high when the bus is free.

I2C is a serial protocol: data moves one bit at a time along the SDA line. It is also synchronous: the bits are sampled using a clock signal shared by the master and the slave. The master always controls the clock.

These are the main I2C terms:

| Term | Meaning |
| --- | --- |
| Transmitter | The device that sends data to the bus. |
| Receiver | The device that receives data from the bus. |
| Master | The device that generates the clock, starts and stops communication, and sends I2C commands. |
| Slave | The device that listens to the bus and is addressed by the master. |
| Multi-master | I2C can have more than one master, and each can send commands. |
| Arbitration | The process that decides which master may use the bus when several want it. |
| Synchronization | The process that synchronizes the clocks of two or more devices. |

### I2C data transfer and timing

#### 1. Bit transfer

One bit of data is transferred for each clock pulse. The SDA signal can change only while SCL is low. While SCL is high, the data must be stable.

![SDA is stable while SCL is high and may change while SCL is low](/images/exp3/bit-transfer.png)

#### 2. Start and stop conditions

Every command from a master starts with a START condition and ends with a STOP condition. For both conditions SCL must be high:

- A high-to-low transition of SDA is a START.
- A low-to-high transition of SDA is a STOP.

![START and STOP conditions on SDA while SCL is high](/images/exp3/start-stop.png)

After a START the bus is busy. Another master can use it only after a STOP is detected. After a START, the master can generate a repeated START. This is the same as a normal START and is usually followed by the slave address.

Microcontrollers with dedicated I2C hardware can detect bus changes easily, so they can also act as I2C slaves. If I2C is implemented in software, the bus signals must be sampled at least twice per clock cycle to detect the changes.

#### 3. I2C data transfer

![Data flow on SDA and SCL, including the acknowledge bit](/images/exp3/data-transfer.png)

The figure shows the data flow on SDA and SCL. Data is transferred in 8-bit packets (bytes). There is no limit on the number of bytes, but each byte must be followed by an acknowledge bit. This bit tells whether the device is ready for the next byte. The master generates the clock pulses for all data bits, including the acknowledge bit.

If the slave does not acknowledge, there is no more data or the device is not ready yet. The master must then generate a STOP or a repeated START condition.

![The receiver pulls SDA low during the ninth clock pulse to acknowledge](/images/exp3/acknowledge.png)

#### 4. I2C synchronization

Each master generates its own clock, and data can change only while the clock is low. Arbitration needs a synchronized clock. Once a master pulls the clock low, it stays low until all masters release it to high. The clock stays high until the first master pulls it low. By watching SCL, the masters synchronize their clocks.

#### 5. Arbitration

Only one master can be active during a normal transfer. If two masters start a command at the same time, the arbitration procedure decides which one wins and continues.

Arbitration is done on SDA while SCL is high. Each master checks that the SDA level on the bus matches the level it is sending. If SDA on the bus is low but the master sent high, that master has lost arbitration. It may keep generating SCL pulses until the byte ends. Then it must release the bus and go into slave mode.

Arbitration can continue until all the data is transferred. So in a multi-master system, each master must watch the bus for collisions and react.

#### 6. Communication with 7-bit addresses

Each slave on the bus must have a unique 7-bit address. A transfer has these parts:

1. A START condition.
2. The 7-bit slave address.
3. The data direction bit: 0 means the master writes to the slave, 1 means the master reads from the slave.
4. The data, written or read.
5. A STOP condition, which also frees the bus.

If the master needs another slave, it can send a repeated START with the new address instead of a STOP. All bytes are sent with the most significant bit (MSB) first.

![A complete I2C frame: START, address, R/W bit, acknowledge, data bytes, STOP](/images/exp3/address-frame.png)

If the master only writes to the slave, the data direction does not change.

![Frame format when the master writes to a slave](/images/exp3/write-format.png)

If the master only reads from the slave, it sends the address with the R/W bit set to read. Then it starts reading.

![Frame format when the master reads from a slave](/images/exp3/read-format.png)

Sometimes the master must write some data and then read from the same slave. It first sends the address with the R/W bit set to write, then some data such as a register address. After writing, it generates a repeated START and sends the address again with the R/W bit set to read. The direction of the transfer changes here, and the master starts reading.

![Frame format when the master writes, then reads, using a repeated START](/images/exp3/combined-format.png)

### Wire library functions

The Arduino `Wire` library provides these functions.

| Function | Description |
| --- | --- |
| `begin()` | Initialise the I2C bus. |
| `end()` | Close the I2C bus. |
| `requestFrom()` | Request bytes from a peripheral device. |
| `beginTransmission()` | Begin queueing up a transmission. |
| `endTransmission()` | Transmit the queued bytes and end the transmission. |
| `write()` | Write data from a peripheral to a controller, or the other way round. |
| `available()` | Return the number of bytes available for retrieval. |
| `read()` | Read a byte that was transmitted from a peripheral to a controller. |
| `setClock()` | Change the clock frequency. |
| `onReceive()` | Register a function to call when a peripheral receives a transmission. |
| `onRequest()` | Register a function to call when a controller requests data. |
| `setWireTimeout()` | Set the timeout for transmissions in controller mode. |
| `clearWireTimeoutFlag()` | Clear the timeout flag. |
| `getWireTimeoutFlag()` | Check whether a timeout has happened since the flag was last cleared. |

### LM75B temperature sensor

The LM75B is the example of an Arduino talking to a sensor over I2C. It is a temperature-to-digital converter. It uses an on-chip band-gap temperature sensor and a sigma-delta analog-to-digital converter. The result is available over the I2C serial connection.

The sensor works because the forward voltage VBE of a silicon diode depends on temperature. If VBE is measured at two different currents IC1 and IC2, the change in VBE is related to temperature by the formula in the figure below, together with the block diagram of the chip.

![The VBE temperature formula and the LM75B block diagram](/images/exp3/lm75b-block.png)

The typical application circuit uses 10 kOhm pull-up resistors on SCL and SDA, a 0.1 uF capacitor across the supply, and 10 kOhm on the OS output. The address pins A2, A1 and A0 are driven by digital logic.

![Typical LM75B application circuit](/images/exp3/lm75b-circuit.png)

![LM75 8-pin package pinout](/images/exp3/lm75-pinout.png)

| Pin | Symbol | Description |
| --- | --- | --- |
| 1 | SDA | Bidirectional serial data |
| 2 | SCL | Serial data clock input |
| 3 | INT/CMPTR | Interrupt or comparator output |
| 4 | GND | System ground |
| 5 | A2 | Address select pin (MSB) |
| 6 | A1 | Address select pin |
| 7 | A0 | Address select pin (LSB) |
| 8 | VDD | Power supply input |

The address inputs A2, A1 and A0 set the three least significant bits of the LM75B 7-bit address. The address on the serial bus must match the LM75B's address before it starts to communicate. The address has this form:

| Bit 6 (MSB) | Bit 5 | Bit 4 | Bit 3 | Bit 2 | Bit 1 | Bit 0 (LSB) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 1 | A2 | A1 | A0 |

The sensor you use is a small board with four wires.

![The LM75B board with red, white, yellow and black wires](/images/exp3/lm75b-board.png)

| LM75B wire | Arduino pin |
| --- | --- |
| Black | GND |
| Red | VCC |
| White | SDA |
| Yellow | SCL |

## Procedure

### Part 1: Connecting the LCD and scanning for its address

The LCD uses I2C, so wiring it takes only four wires. You use the Arduino's default I2C pins, SDA and SCL. Then you install the LCD library and find the address of the LCD with a scanner sketch.

![The back of the LCD with its I2C backpack: SCL, SDA, VCC, GND](/images/exp3/lcd-backpack.png)

![Wiring diagram: LCD connected to an Arduino Uno](/images/exp3/lcd-wiring.png)

| I2C LCD pin | Arduino pin |
| --- | --- |
| GND | GND |
| VCC | 5V |
| SDA | A4 |
| SCL | A5 |

#### Installing the LiquidCrystal_I2C library

Several libraries work with an I2C LCD. This lab uses the one by Marco Schwartz.

1. Download the LiquidCrystal_I2C library as a `.zip` file from its GitHub page, [github.com/marcoschwartz/LiquidCrystal_I2C](https://github.com/marcoschwartz/LiquidCrystal_I2C). The `.zip` file ends up in your Downloads folder.
2. Unzip the file. You get a folder named `LiquidCrystal_I2C-master`.
3. Rename the folder from `LiquidCrystal_I2C-master` to `LiquidCrystal_I2C`.
4. Move the `LiquidCrystal_I2C` folder into the `libraries` folder of your Arduino IDE (usually `Documents/Arduino/libraries`).
5. Close the Arduino IDE and open it again.

#### Getting the LCD address (address scanning)

Before you can show text, you need the I2C address of the LCD. In the manual's example it is `0x27`, but yours can be different. With the LCD wired to the Arduino, upload this I2C scanner sketch.

<<< @/snippets/exp3/i2c-scanner.ino{cpp}

1. Wire the LCD as in the table above.
2. Upload the I2C scanner sketch.
3. Open the Serial Monitor and set the baud rate to 9600.
4. Press the Arduino reset button.
5. Read the address the scanner prints, and write it down.

![Serial Monitor showing the scanner found a device at 0x27](/images/exp3/scanner-output.png)

*Example scanner output. The screenshot was taken at 115200 baud; set your Serial Monitor to 9600 baud, as in the sketch.*

<RecordTable id="part1" title="Part 1 address">

| Item | Value |
| --- | --- |
| LCD I2C address | |

</RecordTable>

<Checklist id="part1" title="Part 1 checklist">

- Does the scanner list a device in the Serial Monitor?
- Did you write down the address of your LCD module?

</Checklist>

### Part 2: Display static text on the LCD

Showing static text is simple: choose where on the screen the characters go, then send the message. This sketch shows "Welcome TO" in the first row, then "BZU" in the second row.

Use the LCD address you found in Part 1 in the `LiquidCrystal_I2C lcd(...)` line.

<<< @/snippets/exp3/lcd-static.ino{cpp}

#### How the code works

1. Include the library:

   ```cpp
   #include <LiquidCrystal_I2C.h>
   ```

2. Set the number of columns and rows of your LCD. If your display has another size, change these variables:

   ```cpp
   int lcdColumns = 16;
   int lcdRows = 2;
   ```

3. Set the display address, the number of columns and the number of rows. Use the address you found in Part 1:

   ```cpp
   LiquidCrystal_I2C lcd(0x27, lcdColumns, lcdRows);
   ```

4. In `setup()`, initialize the display with `init()`:

   ```cpp
   lcd.init();
   ```

5. Turn on the backlight so you can read the characters:

   ```cpp
   lcd.backlight();
   ```

6. To show a message, first set the cursor to where the message starts. This line sets it to the first column of the first row:

   ```cpp
   lcd.setCursor(0, 0);
   ```

   Column 0 is the first column, 1 is the second column, and so on.

7. Print the message with `print()`:

   ```cpp
   lcd.print("Welcome TO");
   ```

8. Wait one second, then clear the display with `clear()`:

   ```cpp
   lcd.clear();
   ```

9. Set the cursor to a new position, first column of the second row, and print the second message. Then the process repeats:

   ```cpp
   lcd.setCursor(0, 1);
   ```

These are the functions to control and write on the display:

| Function | What it does |
| --- | --- |
| `lcd.init()` | Initializes the display. |
| `lcd.backlight()` | Turns the LCD backlight on. |
| `lcd.setCursor(column, row)` | Moves the cursor to a column and row. |
| `lcd.print(text)` | Prints a message at the cursor. |
| `lcd.clear()` | Clears the display. |

<Checklist id="part2" title="Part 2 checklist">

- Does "Welcome TO" appear in the first row?
- Does "BZU" appear in the second row after one second?

</Checklist>

### Part 3: I2C communication between two Arduinos

Connect two Arduinos with I2C: one is the master and the other is the slave. The slave sends characters to the master, starting from `'0'` and ending with `'z'`.

![Two Arduinos wired for I2C: A4 to A4, A5 to A5, and a common ground](/images/exp3/two-arduinos.png)

| Master pin | Slave pin |
| --- | --- |
| A4 (SDA) | A4 (SDA) |
| A5 (SCL) | A5 (SCL) |
| GND | GND |

Master code:

<<< @/snippets/exp3/master-chars.ino{cpp}

Slave code:

<<< @/snippets/exp3/slave-chars.ino{cpp}

1. Build the circuit in the figure. Make sure the grounds are common.
2. Compile and upload the master code to the first Arduino.
3. Compile and upload the slave code to the second Arduino.
4. Open the Serial Monitor for the master. Select the master's port, because the Serial Monitor may still be on the slave Arduino.

<Checklist id="part3" title="Part 3 checklist">

- Does the Serial Monitor of the master show a stream of characters from the slave?
- Does the stream start at `0` and go up to `z`, then start again?

</Checklist>

### Part 4: Two Arduinos and an LCD

Read an analog value on the slave Arduino and show it on the LCD that is connected to the master Arduino.

Wire the two Arduinos as in Part 3. Then add the LCD and the potentiometer:

| Component pin | Board pin |
| --- | --- |
| LCD GND | Master GND |
| LCD VCC | Master 5V |
| LCD SDA | Master SDA (A4) |
| LCD SCL | Master SCL (A5) |
| Potentiometer | Slave A0 |

::: tip
To find the SDA and SCL pins on the master, flip the Arduino over. SCL and SDA are written on the back of some pins.
:::

Master code (use the LCD address you found in Part 1 in `LiquidCrystal_I2C lcd(...)`):

<<< @/snippets/exp3/master-lcd.ino{cpp}

Slave code:

<<< @/snippets/exp3/slave-pot.ino{cpp}

1. Build the same circuit as in Part 3.
2. Connect the LCD to the master's SCL and SDA pins.
3. Connect the potentiometer to the slave on A0.
4. Compile and upload the master code to the first Arduino.
5. Compile and upload the slave code to the second Arduino.
6. Open the Serial Monitor for the master. Select the master's port, because the Serial Monitor may still be on the slave Arduino.

<Checklist id="part4" title="Part 4 checklist">

- Does the LCD show "Reading = " followed by a number?
- Does the number change when you turn the potentiometer?
- Does the Serial Monitor of the master show the MSB, the LSB and the analog value?

</Checklist>

### Part 5: Arduino and the LM75B temperature sensor

Read the temperature from the LM75B over I2C. Test the code below. The address of the LM75B is not given. You must find it using the theory in the Background section: the address has the form `1001 A2 A1 A0`.

Wire the sensor as in the wiring table in the Background section.

| LM75B wire | Arduino pin |
| --- | --- |
| Black | GND |
| Red | VCC |
| White | SDA |
| Yellow | SCL |

<<< @/snippets/exp3/lm75b.ino{cpp}

1. Wire the LM75B to the Arduino.
2. Work out the LM75B address from the theory and write it in the code, in place of the TODO.
3. Upload the sketch.
4. Open the Serial Monitor at 9600 baud and read the temperature in Celsius and Fahrenheit.

<RecordTable id="part5" title="Part 5 address and readings">

| Item | Value |
| --- | --- |
| LM75B address | |
| Temperature (Celsius) | |
| Temperature (Fahrenheit) | |

</RecordTable>

<Checklist id="part5" title="Part 5 checklist">

- Did you find the LM75B address from the theory?
- Can you read the temperature in the Serial Monitor?
- Do the Celsius and Fahrenheit values agree with each other?

</Checklist>
