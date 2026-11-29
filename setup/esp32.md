---
title: ESP32 in the Arduino IDE
description: Install the ESP32 board package in the Arduino IDE, select the board and port, and upload a first sketch.
order: 6
outline: deep
---

# ESP32 in the Arduino IDE

The ESP32 experiments use the Arduino IDE with the Espressif ESP32 board package. The package adds the ESP32 boards, the compiler and the FreeRTOS libraries to the IDE. Install it once. The lab PCs may already have it.

You need [Arduino IDE 2](https://www.arduino.cc/en/software). The [Arduino IDE](./arduino) page explains how to install it, upload a sketch and use the Serial Monitor.

## 1. Add the ESP32 board package

The package is published by Espressif, the maker of the ESP32. The steps below follow Espressif's [installing guide](https://docs.espressif.com/projects/arduino-esp32/en/latest/installing.html).

1. Open **File**, then **Preferences** (on macOS: **Arduino IDE**, then **Settings**).
2. In **Additional boards manager URLs**, paste this address. If the box already has an address, add this one after a comma.

   ```text
   https://espressif.github.io/arduino-esp32/package_esp32_index.json
   ```

3. Click **OK**.
4. Open the **Boards Manager** (the board icon on the left, or **Tools**, then **Board**, then **Boards Manager**).
5. Search for `esp32`. Pick the package **esp32 by Espressif Systems**.
6. Click **Install**. The download is large, so it takes a few minutes.

## 2. Select the board and port

1. Plug the ESP32 into the PC with a USB cable. Use a data cable. Some cables only carry power.
2. Open **Tools**, then **Board**, then **esp32**. Choose **ESP32 Dev Module** for a generic ESP32 DevKit board. If your board has its own entry, choose that one.
3. Open **Tools**, then **Port**, and choose the new serial port (`COMx` on Windows, `/dev/cu.usbserial…` or `/dev/cu.SLAB_USBtoUART` on macOS, `/dev/ttyUSB0` on Linux).

You can also use the board and port drop-down at the top of the window.

If no port appears, the PC may need the driver for the USB-to-serial chip on the board (CP210x or CH340). Espressif lists the steps in its guide to [establishing a serial connection](https://docs.espressif.com/projects/esp-idf/en/latest/esp32/get-started/establish-serial-connection.html).

## 3. Upload a sketch

1. Open **File**, then **Examples**, then **01.Basics**, then **Blink**. Or use any sketch from the experiment.
2. Click **Upload**.
3. Wait for *Done uploading* in the output pane.
4. To read `Serial` output, open the Serial Monitor and set the baud rate to the number in `Serial.begin()`. The ESP32 sketches in this lab use 115200.

::: warning If the upload stops at "Connecting..."
Hold the **BOOT** button on the board until the output pane shows that the upload has started, then release it. Some boards need this to enter the upload mode.
:::

## Troubleshooting

| Symptom | Cause and fix |
| --- | --- |
| No port appears | Try another USB cable or port. Install the USB-to-serial driver for your board. |
| Upload stays at `Connecting...` | Hold **BOOT** while the upload starts. Check that the board and port are the right ones. |
| `fatal error: freertos/FreeRTOS.h: No such file or directory` | The board selected is not an ESP32. Choose the ESP32 board under **Tools**, then **Board**. |
| Serial Monitor shows garbage | The baud rate in the monitor does not match `Serial.begin()`. Set it to 115200. |
| Sketch does not start after the upload | Press the **EN** (reset) button on the board. |
