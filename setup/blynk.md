---
title: ESP32 and Blynk
description: Set up a Blynk account, template, device, datastreams and app dashboard, then control an LED on the ESP32 from your phone.
order: 7
outline: deep
---

# ESP32 and Blynk

This guide supports the course project (an RTOS project on the ESP32) and shows how to connect the ESP32 to the Blynk IoT platform and control an LED from the Blynk app.

## Introduction

### ESP32 overview

The ESP32 is a microcontroller designed by Espressif Systems. It is widely used in IoT applications because of its many features.

| Feature | Details |
| --- | --- |
| Wi-Fi and Bluetooth | Built-in 802.11 b/g/n Wi-Fi. Bluetooth 4.2 and BLE (Bluetooth Low Energy) for talking to nearby devices. |
| Processing power | Dual-core 32-bit processor, up to 240 MHz. 520 KB SRAM and optional external flash memory. |
| Low power | Several power modes for battery-operated devices. |
| Peripherals | GPIO, ADC, DAC, PWM, SPI, I2C, UART and more, for sensors, displays and actuators. |
| Open-source SDK | Supported by Espressif's frameworks: Arduino, ESP-IDF and MicroPython. |

### ESP32 pinout

![Pinout of the ESP32 WROOM DevKit board](/images/blynk/esp32-pinout.png)

*Figure 1: ESP32 pinout [1].*

### Applications of the ESP32

- Home automation systems.
- Smart agriculture and IoT weather stations.
- Wearable technology and health monitoring.
- Industrial automation and monitoring.

### Blynk IoT platform overview

Blynk is a platform that makes it easier to build IoT applications. It gives you tools to connect devices, manage them remotely and show their data in real time.

**Key features of Blynk**

| Feature | Details |
| --- | --- |
| Cross-platform | iOS and Android apps and web dashboards for monitoring and controlling devices. |
| Cloud connectivity | Devices connect to the Blynk Cloud for data exchange and remote access. |
| Widgets | Dashboards built from widgets such as buttons, sliders, charts and labels. |
| Easy integration | Works with ESP32, ESP8266, Arduino, Raspberry Pi and other popular hardware. |
| Templates | Reusable templates set up projects quickly and manage many devices. |
| Secure communication | TLS encryption protects the link between devices and the cloud. |

**How Blynk works**

1. **Blynk Cloud:** the central hub that manages devices and data. Devices connect to the cloud with an authentication token.
2. **Mobile app:** a graphical interface for monitoring and controlling devices remotely.
3. **Device firmware:** runs on the microcontroller (for example the ESP32). It talks to sensors and actuators and sends and receives data from the Blynk Cloud.

### ESP32 with Blynk

- **Setup:**
  - Install the Blynk library in the Arduino IDE.
  - Configure the device with the Wi-Fi credentials, the authentication token and the Blynk template details.
- **Authentication token:** a unique string from Blynk that connects the ESP32 to the cloud project.
- **Template configuration:** a template in the Blynk Cloud defines the structure of the data and the interface in the app.
- **Programming flow:**
  - Initialize the Wi-Fi and Blynk libraries in the firmware.
  - Call `Blynk.run()` in the main loop to handle communication with the Blynk Cloud.
- **Sensors and actuators:** the ESP32 can work with temperature sensors, motion detectors, relays, LEDs and more. The Blynk app can show and control their data.

**Advantages of using the ESP32 with Blynk**

- **Rapid development:** cloud integration and app creation are simple.
- **Remote access:** monitor and control devices from anywhere with the Blynk app or the web dashboard.
- **Low cost:** the ESP32 is cheap, and Blynk has free and paid plans.
- **Scalable:** suits a single hobby project or a large IoT deployment.

### Example use case: IoT-controlled LED

- **Hardware:** ESP32, LED and a resistor.
- **Software:** Blynk app.
- **Implementation:**
  - Set up the ESP32 to connect to Wi-Fi and the Blynk Cloud.
  - Create a virtual button widget in the Blynk app to control the LED.
  - In the ESP32 firmware, set the LED state from the commands sent by the app (toggle ON and OFF).
  - Add a virtual LCD widget in the app to show the current LED state (ON or OFF).

## Getting started with Blynk

This section sets up your Blynk account and the app that controls your IoT devices.

### Create an account on the Blynk website

Go to [blynk.io](https://blynk.io/) and sign up.

![The Blynk website](/images/blynk/website.png)

*Figure 2: Blynk website.*

After you sign up, log in to your account. You can then build IoT projects.

### Download the Blynk app

The Blynk app is available for Android and iOS. Search for "Blynk" in the Google Play Store or the Apple App Store.

![The Blynk app in the store](/images/blynk/app-store.png)

*Figure 3: Blynk app.*

Install the app on your phone and open it.

### Log in to the app

Log in to the app with the same account you used on the Blynk website. This connects the app to the same account, so your projects sync between the app and the website.

## Setting up the Blynk project

### Create a new template

A Blynk template is a reusable structure. It holds your IoT project settings: datastreams, devices and widgets. Templates make it easier to manage and scale an IoT solution.

Create a new template on the Blynk platform.

![Creating a new template](/images/blynk/new-template.png)

*Figure 4: Creating a new template.*

Fill in the template name, the device type and the connection type. For the ESP32, choose Wi-Fi as the connection type.

![Template options](/images/blynk/template-options.png)

*Figure 5: Template options.*

### Create a new device

After you define the template, create a new device based on it.

![Adding a new device](/images/blynk/add-device.png)

*Figure 6: Adding a new device.*

Select the **From Template** option to link the new device to the template you created.

![Selecting the From Template option](/images/blynk/from-template.png)

*Figure 7: Selecting the "From Template" option.*

![Linking the device with the template](/images/blynk/new-device-form.png)

*Figure 8: Link with the template.*

When the device is created, the platform shows the **Template ID**, the **Template Name** and the **Auth Token**. Copy these values. You need them in your code later.

![Template information of the new device](/images/blynk/device-info.png)

*Figure 9: Retrieving the template information.*

::: warning
Keep the auth token private. Anyone who has it can control your device.
:::

The device is an IoT-enabled microcontroller (the ESP32). It connects to the Blynk Cloud. This lets you control and monitor hardware such as LEDs, buttons and other parts from a mobile app or a web interface.

### Add datastreams for the LCD and the button

A datastream is a channel that defines how data moves between your IoT device and the Blynk platform. It sets the pin (virtual, digital or analog), the data type (for example integer or string) and the direction (input or output). Datastreams let you control a device or show data on the app or dashboard.

Create two datastreams:

| Datastream | Virtual pin | Data type |
| --- | --- | --- |
| Virtual LCD | V0 (for example) | String |
| Virtual button | V1 (for example) | Integer |

![Creating new datastreams](/images/blynk/new-datastream.png)

*Figure 10: Creating new datastreams.*

Assign a virtual pin to the LCD (for example V0) and configure the button on another pin (for example V1).

![Virtual LCD datastream configuration](/images/blynk/datastream-lcd.png)

*Figure 11: Virtual LCD configuration.*

![Virtual button datastream configuration](/images/blynk/datastream-button.png)

*Figure 12: Virtual button configuration.*

When both datastreams are configured, the datastream page looks like Figure 13. Save and apply your changes.

![The finished datastream list](/images/blynk/datastreams-final.png)

*Figure 13: Final datastream setup.*

### Access the mobile app

You can control and monitor the device with the Blynk mobile app. The link to the app is on the mobile dashboard page.

![The mobile dashboard page of the template](/images/blynk/mobile-app-link.png)

*Figure 14: Mobile app.*

### Edit the dashboard and configure the switch

After you create the datastreams, edit the Blynk web dashboard. Add a switch widget to control the LED.

![Adding a switch to the dashboard](/images/blynk/add-switch.png)

*Figure 15: Adding a switch to the dashboard.*

In the switch settings, choose the datastream you created for the LED button. The switch on the dashboard then controls the LED connected to the ESP32.

![Switch settings](/images/blynk/switch-settings.png)

*Figure 16: Configuring switch settings.*

Click **Save and Apply** after you make the changes.

### Add the hotspot name for network configuration

The ESP32 must connect to your local network. Add the hotspot name for it. In the dashboard, click the **Info & Metadata** option.

![The Info and Metadata option](/images/blynk/info-metadata.png)

*Figure 17: Press Info & Metadata.*

Then enter your hotspot name (SSID) in the field provided.

![Entering the hotspot name](/images/blynk/hotspot-name.png)

*Figure 18: Adding the hotspot name.*

After these steps, the device is set up to connect to the Wi-Fi network and talk to the Blynk app.

## Configuring widgets in the Blynk app

Open the Blynk app and add the widgets. The app has many widgets, so first choose the template you are working on. After you select the template, tap **Edit** to start customizing.

![Selecting the template and tapping Edit](/images/blynk/select-template-edit.png)

*Figure 19: Select the template and edit.*

In edit mode, add a **Button** widget. This button controls the LED through the datastream you created. You can also look at the display settings to change how the button looks.

![Button widget configuration](/images/blynk/button-widget.png)

*Figure 20: Button widget configuration.*

Next, add an **LCD** widget. It shows the state of the LED, so set its datastream to the LCD datastream you created. Again, you can change the display settings to adjust the look and layout of the widget.

![LCD widget configuration](/images/blynk/lcd-widget.png)

*Figure 21: LCD widget configuration.*

The app interface now looks like Figure 22. The button and the LCD widget are set up to control and show the LED state.

![The initial app layout with the LCD and the button](/images/blynk/initial-layout.png)

*Figure 22: Initial interface layout.*

## ESP32 connection and code

Connect the LED to the ESP32.

| Component pin | Board pin |
| --- | --- |
| LED anode, through a series resistor | GPIO2 |
| LED cathode | GND |

Many ESP32 boards also have a built-in LED on GPIO2. The same pin controls it.

![The LED wired to the ESP32 on a breadboard](/images/blynk/led-wiring.png)

*Figure 23: ESP32 pin connection for the LED.*

Next, write the code in the Arduino IDE. Make sure the ESP32 board package and the Blynk library are installed (see [ESP32 in the Arduino IDE](./esp32)). To install the library, open the **Library Manager** and search for **Blynk**.

The code starts by defining the template ID, the template name and the authentication token. Blynk generated these when you created the template. Replace the `YOUR_...` values with your own.

<<< @/snippets/blynk/led_control.ino{cpp}

The code controls the LED on the ESP32 with the virtual button in the Blynk app. It works as follows.

1. **Setup**
   - The code includes the libraries for Wi-Fi and Blynk.
   - The ESP32 connects to the Wi-Fi network with the SSID and password you give.
   - A virtual LCD widget is created on virtual pin V0. It shows the LED state (ON or OFF).
2. **Button press event, `BLYNK_WRITE(V1)`**
   - The Blynk app sends a signal to the ESP32 when you press the virtual button on V1.
   - This triggers the function `BLYNK_WRITE(V1)`. It reads the button state: 0 for OFF, 1 for ON.
3. **LED control**
   - If the state is 1, the LED turns on: the code writes HIGH to GPIO2.
   - If the state is 0, the LED turns off: the code writes LOW to GPIO2.
4. **LCD update**
   - The LCD widget shows the current LED state. When the LED is on, it shows "LED State: ON". When the LED is off, it shows "LED State: OFF".
5. **Looping**
   - `loop()` runs `Blynk.run()` all the time. This keeps the link to the Blynk server and updates the device state.

## Testing the system

Upload the code to the ESP32. You can now switch the LED on and off from the Blynk app. The app interface updates in real time when you toggle the button.

![The app in the OFF and ON states](/images/blynk/app-states.png)

*Figure 24: App ON/OFF states.*

For example, when you press the ON button, the switch on the Blynk website also changes to ON, and the LED on the ESP32 turns on.

![The website switch updated to ON](/images/blynk/website-switch-on.png)

*Figure 25: Website switch updated to ON.*

![The LED turned on at the ESP32](/images/blynk/led-on.png)

*Figure 26: LED turned on at the ESP32.*

## References

1. [ESP32 pinout reference, uPesy](https://www.upesy.com/blogs/tutorials/esp32-pinout-reference-gpio-pins-ultimate-guide), last accessed 12/12/2024.
2. [Guide to IoT with the ESP32, Nabto](https://www.nabto.com/guide-to-iot-esp-32/), last accessed 12/12/2024.
3. [DOIT ESP32 DevKit v1 pinout and specs, mischianti.org](https://mischianti.org/doit-esp32-dev-kit-v1-high-resolution-pinout-and-specs/), last accessed 12/12/2024.
4. [Blynk documentation](https://docs.blynk.io/en), last accessed 13/12/2024.
