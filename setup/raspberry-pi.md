---
title: Raspberry Pi
description: Install the GPIO, camera, OpenCV, serial and Arduino IDE software that Experiment 7 needs on the Raspberry Pi.
order: 5
outline: deep
---

# Raspberry Pi

Experiment 7 runs on a **Raspberry Pi 2 Model B**. You write Python programs with **Thonny** or with a terminal and a text editor, and you install the extra libraries from a terminal on the Pi. The lab Raspberry Pi boards already have them.

Run every command in this page in the terminal on the Raspberry Pi (**LXTerminal** on the toolbar).

::: info
The commands use the Python 2 package names from the original manual. On a newer Raspberry Pi OS that uses Python 3, install `python3-rpi.gpio`, `python3-opencv` and `python3-serial` instead, and run your programs with `python3`.
:::

## 1. Thonny

**Thonny** is the Python IDE for this lab. It comes with Raspberry Pi OS. To install it on another computer, download it from [thonny.org](https://thonny.org/).

## 2. Install the RPi.GPIO library

The `RPi.GPIO` library lets Python programs control the GPIO pins.

```sh
sudo apt-get update
sudo apt-get install python-dev python-rpi.gpio
```

## 3. Raspberry Pi camera

Enable the camera in the configuration tool:

```sh
sudo raspi-config
```

Capture an image:

```sh
raspistill -o image.jpg
```

Record a 10-second video:

```sh
raspivid -o video.h264 -t 10000
```

## 4. Web camera

Install the web camera tools:

```sh
sudo apt-get install fswebcam
sudo apt-get install ffmpeg
sudo apt-get install mplayer
```

Capture a still image from the web camera:

```sh
fswebcam -d /dev/video0 -r 640x480 pic.jpeg
```

Record a video, where `video name` is the file name you choose:

```sh
raspivid -o "video name".h264 -t 10000
```

`raspivid` records from the Raspberry Pi camera module (section 3), not from a USB web camera. It is listed here as in the original manual.

## 5. Install OpenCV

OpenCV is the computer vision library used for face detection in Experiment 7.

```sh
sudo apt-get install libopencv-dev python-opencv
```

## 6. Arduino and the Raspberry Pi

To connect an Arduino to the Raspberry Pi:

1. Connect the Raspberry Pi to the Arduino with a USB cable.
2. Install the Arduino IDE on the Raspberry Pi:

   ```sh
   sudo apt-get install arduino
   ```

3. Install the serial library for Python:

   ```sh
   sudo apt-get install python-serial
   ```
