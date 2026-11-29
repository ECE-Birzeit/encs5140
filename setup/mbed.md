---
title: Mbed Studio
description: Install Mbed Studio, create a program for the LPC1768 board, import the TextLCD library and set up Tera Term.
order: 4
outline: deep
---

# Mbed Studio

Experiment 6 programs the **mbed LPC1768** board on the didactic board with **Mbed Studio**. It also uses **Tera Term** to talk to the board over USB. The lab PCs already have both.

## 1. Install the software

::: warning
Arm shut down the mbed website in July 2026. Links to `os.mbed.com` in this manual, including the TextLCD page below, now redirect to the Arm Mbed GitHub page.
:::

1. Download **Mbed Studio** from the [official Mbed Studio release page](https://github.com/ARMmbed/mbed-studio) and install it.
2. Download **Tera Term** from the [Tera Term project page](https://teratermproject.github.io/index-en.html) and install it.

## 2. Configure Mbed Studio

1. **Set the target device.** Make sure the **Target** drop-down shows **mbed LPC1768**.

   ![Mbed Studio with the target set to mbed LPC1768](/images/exp6/studio-target.png)

   *Figure 1: Configure the target device*

2. **Create a new program.** Choose **File**, then **New Program**. In the **Example program** list, select **empty Mbed OS program** under **MBED OS 5**.

   ![The New program dialog with empty Mbed OS program selected under MBED OS 5](/images/exp6/studio-new-program.png)

   *Figure 2: Configure a new project*

3. **Name the program.** Give the program a name. Under **Mbed OS location**, choose the first option (**Store the project in a directory...**) if this is the first project you create. Otherwise choose the second option (**Link to an existing Mbed OS installation...**).

Put your code in `main.cpp`. To run it, click **Build**, save the generated binary to the **MBED** drive and reset the board. Experiment 6 shows this in its first part.

## 3. Import the TextLCD library

The LCD on the didactic board needs the **TextLCD** library.

1. Open the [TextLCD documentation page](https://os.mbed.com/users/simon/code/TextLCD/docs/308d188a2d3a/classTextLCD.html).
2. In the right panel, select **Import into Mbed Studio**, and copy the link.
3. In Mbed Studio, open the **Libraries** section and click the **+** sign.
4. Paste the link into the **URL** field, then click **Next** and **Finish**.

## 4. Configure Tera Term

Tera Term shows what the board prints over USB, and sends the characters you type.

1. Open Tera Term. In the **New connection** window, choose **Serial** and select the **mbed Serial Port**.

   ![The Tera Term New connection window with the mbed Serial Port selected](/images/exp6/teraterm-connection.png)

   *Figure 3: Open the Tera Term program*

2. Open **Setup**, then **Terminal**. Set **Receive** and **Transmit** to **CR+LF** and tick **Local echo**.

   ![The Tera Term Terminal setup window with CR+LF and Local echo highlighted](/images/exp6/teraterm-terminal.png)

   *Figure 4: Configure terminal settings*

3. Open **Setup**, then **Serial port**. Set the **Baud rate** to **115200**. Keep the other values: 8 bit, no parity, 1 stop bit, no flow control.

   ![The Tera Term Serial port setup window with the baud rate highlighted](/images/exp6/teraterm-serial.png)

   *Figure 5: Select the serial port*

::: tip
If Tera Term does not detect the serial port, close Mbed Studio, configure Tera Term first, then reopen Mbed Studio.
:::
