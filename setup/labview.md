---
title: LabVIEW and LINX
description: Install LabVIEW, the LINX toolkit and the NI-VISA driver, then connect LabVIEW to an Arduino through the LINX Firmware Wizard.
order: 3
outline: deep
---

# LabVIEW and LINX

Experiment 4 uses LabVIEW alone. Experiment 5 adds the **LINX toolkit**, which lets LabVIEW read and write the pins of an Arduino. The lab PCs already have everything installed. Follow this page to set up your own computer.

## 1. Install LabVIEW

Download **LabVIEW Community Edition** from NI's official page: [ni.com LabVIEW Community Edition](https://www.ni.com/en/support/downloads/software-products/download.labview.html). Install it with the defaults.

## 2. Install the LINX toolkit

LINX is an open-source toolkit by Digilent. It is distributed as a VI package, and you install it with **VI Package Manager (VIPM)**.

1. Install VIPM from its official download page: [vipm.io/download](https://www.vipm.io/download/). Then, in LabVIEW, open **Tools** then **VI Package Manager**. VIPM opens.
2. Type `LINX` in the search box.
3. Select **Digilent LINX** in the list and press **Install**.

![VI Package Manager with Digilent LINX selected](/images/exp5/vipm-linx.png)

*Install the LINX toolkit from VIPM.*

## 3. Install the NI-VISA driver

LabVIEW talks to the Arduino's serial port through NI-VISA. Download it from NI's official page: [ni.com NI-VISA driver](https://www.ni.com/en/support/downloads/drivers/download.ni-visa.html). Install it with the defaults and restart the PC if the installer asks.

## 4. Connect LabVIEW to the Arduino

The LINX Firmware Wizard loads the LINX firmware onto the board. LabVIEW then controls the board over USB.

1. Plug the Arduino into the PC with its USB cable.
2. In LabVIEW, open **Tools**, then **MakerHub**, then **LINX**, then **LINX Firmware Wizard**.

   ![The Tools menu with MakerHub, LINX and LINX Firmware Wizard](/images/exp5/linx-menu.png)

   *The LINX Firmware Wizard menu.*

3. Choose the board. Set **Device Family** to **Arduino**, **Device Type** to **Arduino Uno** (the board used in the lab), and **Firmware Upload Method** to **Serial / USB**. Click **Next**.

   ![The wizard with Arduino, Arduino Uno and Serial / USB selected](/images/exp5/wizard-board.png)

   *Selecting the Arduino board.*

4. Choose the board's COM port from the drop-down. Click **Next** and finish the wizard.

   ![The wizard port drop-down listing COM3, COM4 and COM5](/images/exp5/wizard-port.png)

   *Selecting the Arduino port.*

Once the wizard finishes, the board is ready for [Experiment 5](/experiments/exp5-labview-linx).
