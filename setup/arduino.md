---
title: Arduino IDE
description: Install the Arduino IDE, select the Arduino Uno, upload a sketch, use the Serial Monitor and Serial Plotter, and install libraries.
order: 2
---

# Arduino IDE

Experiments 1, 2, 3 and 5 use the **Arduino Uno**. The Arduino IDE runs on Windows, macOS and Linux, and the lab PCs already have it.

## 1. Install the Arduino IDE

1. Download **Arduino IDE 2** from [arduino.cc/en/software](https://www.arduino.cc/en/software) and install it with the defaults. On Windows, accept the USB driver prompts.
2. Plug the Uno in with its USB cable. The green **ON** LED lights.
3. Pick the board and port from the drop-down at the top of the window, or from the **Tools** menu:
   - **Tools**, then **Board**, then **Arduino AVR Boards**, then **Arduino Uno**
   - **Tools**, then **Port**, then the port labelled *Arduino Uno* (`COMx` on Windows, `/dev/cu.usbmodem…` on macOS)

## 2. Upload a sketch

| Action | Button | Shortcut |
| --- | --- | --- |
| Verify (compile only) | check mark | <kbd>Ctrl</kbd>+<kbd>R</kbd> |
| Upload to the board | right arrow | <kbd>Ctrl</kbd>+<kbd>U</kbd> |
| Serial Monitor | magnifier, top right | <kbd>Ctrl</kbd>+<kbd>Shift</kbd>+<kbd>M</kbd> |

**File**, then **New Sketch** opens an empty sketch with `setup()` and `loop()`. Paste your code over it, then click **Upload**. The output pane ends with *Done uploading* and the board starts running the new sketch at once. It keeps running it, even after a power cycle, until you upload something else.

## 3. Serial Monitor and Serial Plotter

The **Serial Monitor** shows what the sketch sends with `Serial.print()`. Set the baud rate in its drop-down to the same number as `Serial.begin()` in your code, normally 9600.

The **Serial Plotter** is in **Tools**, then **Serial Plotter**. It graphs the numbers the sketch prints, one per line. Set its baud rate to the same value as `Serial.begin()`.

## 4. Working with two boards

Some experiments use two Uno boards at once. Each board gets its own USB port, and you upload one sketch to each. Select the port of the board you are uploading to each time. Disconnect the wires on pins 0 and 1 before you upload, then reconnect them.

## 5. Install a library

Some experiments use libraries that do not come with the IDE. Open the **Library Manager** (the books icon on the left, or **Sketch**, then **Include Library**, then **Manage Libraries…**), search for the name the experiment gives, and click **Install**. If the experiment gives a `.zip` file instead, use **Sketch**, then **Include Library**, then **Add .ZIP Library…**, or follow the steps in the experiment.

## Troubleshooting

| Symptom | Cause and fix |
| --- | --- |
| Upload fails with `avrdude: stk500_getsync() attempt 1 of 10: not in sync` | Wrong board or port. Re-select both in **Tools**. Unplug anything wired to pins 0 and 1, which share the USB serial line. |
| No port appears | Try another cable, since some are power-only. On Windows, check *Device Manager* for an unknown device and reinstall the IDE's drivers. |
| Serial Monitor shows garbage | The baud rate in the monitor does not match `Serial.begin()`. |
| `fatal error: <name>.h: No such file or directory` | The library is not installed. See [Install a library](#_5-install-a-library). |
