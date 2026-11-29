---
title: FreeRTOS on the ESP32
short: FreeRTOS on the ESP32
description: Create FreeRTOS tasks on both cores of the ESP32 and make them share data with queues and a critical section.
part: "RTOS and Multiprocessing Module"
outline: deep
---

# FreeRTOS on the ESP32

This lab introduces the ESP32 microcontroller and the FreeRTOS real-time kernel that runs on it. You create tasks, pin them to the two processor cores, and make them talk to each other through a queue and through shared variables protected by a critical section. The tasks read sensors and drive LEDs.

## Objectives

- Understand the basic architecture and features of the ESP32 microcontroller.
- Learn what a Real-Time Operating System (RTOS) is and how task scheduling works.
- Create and manage tasks using FreeRTOS on the ESP32.
- Implement inter-task communication using queues and mutexes.
- Verify the execution of tasks on different cores of the ESP32.
- Control peripherals (LEDs, sensors) using FreeRTOS tasks.

## Tools required

| Item | Notes |
| --- | --- |
| ESP32 development board | For example the ESP32 DevKitC. |
| USB cable | Connects the ESP32 to the PC. |
| Arduino IDE | With ESP32 board support installed. See [ESP32 in the Arduino IDE](/setup/esp32). |
| LEDs, resistors and connecting wires | |
| Ultrasonic sensor | HC-SR04, or another simple input sensor. |
| Potentiometer | For the analog input experiments. |
| Breadboard | For prototyping. |
| PC with a serial monitor | For debugging and for watching task output. |

## Background

### ESP32 overview

The ESP32 is a microcontroller designed by Espressif Systems. It is widely used in IoT applications because of its many features.

**Key features**

| Feature | Details |
| --- | --- |
| Wi-Fi and Bluetooth | Built-in 802.11 b/g/n Wi-Fi. Bluetooth 4.2 and BLE (Bluetooth Low Energy) for talking to nearby devices. |
| Processing power | Dual-core 32-bit processor, up to 240 MHz. 520 KB SRAM and optional external flash memory. |
| Low power | Several power modes for battery-operated devices. |
| Peripherals | GPIO, ADC, DAC, PWM, SPI, I2C, UART and more, for sensors, displays and actuators. |
| Open-source SDK | Supported by Espressif's frameworks: Arduino, ESP-IDF and MicroPython. |

**Typical applications**

- Home automation systems.
- Smart agriculture and IoT weather stations.
- Wearable technology and health monitoring.
- Industrial automation and monitoring.

### ESP32 pinout

![Pinout of the ESP32 WROOM DevKit board](/images/exp8/esp32-pinout.png)

*Figure 1: ESP32 pinout.*

### What is an RTOS?

Operating systems such as Linux and Windows let several programs run at the same time. This is called multi-tasking. In reality, each processor core runs only one thread of execution at any moment. A part of the operating system called the **scheduler** decides which program runs when. It switches between programs so quickly that they appear to run together.

The scheduler defines the type of operating system:

- A multi-user system such as Unix makes sure each user gets a fair share of processing time.
- A desktop system such as Windows tries to keep the computer responsive to its user.
- The scheduler in a **Real-Time Operating System (RTOS)** gives a predictable execution pattern. This is called deterministic.

Determinism matters for embedded systems because they often have real-time requirements. A real-time requirement says the system must respond to an event within a strictly defined time, the **deadline**. A system can only guarantee to meet its deadlines if the behavior of the scheduler can be predicted.

An RTOS usually lacks the advanced features of Linux and Windows. It puts the emphasis on compactness and speed of execution.

### Benefits of real-time kernels

- Timing is handled by the kernel, which gives the application a time-related API.
- Maintainability and extensibility, because tasks or modules have few dependencies on each other.
- Modularity, because tasks are independent.
- Easier testing.

### Characteristics of a task

A real-time application that uses an RTOS can be built as a set of independent tasks. Each task runs in its own context and does not depend on other tasks or on the scheduler. Only one task can run at a time on a core, and the scheduler decides which one. The scheduler may start and stop each task many times (swap it in and out) while the application runs.

A task does not know what the scheduler is doing. So the scheduler must make sure that, when a task is swapped in, the processor context (register values, stack contents and so on) is exactly what it was when the task was swapped out. To do this, each task has its own stack. When a task is swapped out, its context is saved on its stack. When the task is swapped back in, the context is restored from the stack.

### What is FreeRTOS?

FreeRTOS is an RTOS small enough to run on a microcontroller, although it is not limited to microcontrollers. Its scheduler, like other traditional real-time schedulers, gets determinism by letting you give each thread of execution a **priority**. The scheduler uses the priority to choose what runs next. In FreeRTOS a thread of execution is called a **task**.

A microcontroller is a small processor with limited resources. On a single chip it holds the processor, read-only memory (ROM or flash) for the program, and RAM for the data the program uses. The program normally runs directly from the read-only memory.

Microcontrollers are used in deeply embedded applications. In these, you never see the processor or its software, and the device has one specific job. The size limits and the dedicated purpose rarely justify a full RTOS, or even allow one. So FreeRTOS provides only the core real-time scheduling, inter-task communication, timing and synchronization functions. This is why it is better described as a real-time kernel or real-time executive. Extra functions, such as a command console or a networking stack, can be added as separate components.

FreeRTOS supports more than 35 architectures, including ARM, AVR, PIC (PIC18, PIC24, dsPIC and PIC32) and x86. Release 10.4.3 (December 14, 2020) was the latest when this manual was written.

In summary, FreeRTOS is a real-time kernel and scheduler on which embedded applications can be built to meet hard real-time requirements. It lets an application be organized as a set of independent threads of execution, the tasks.

### The FreeRTOS kernel

FreeRTOS was developed with the world's leading chip companies over 18 years. It is a market-leading RTOS for microcontrollers and small microprocessors. It is distributed freely under the MIT open-source license. It includes a kernel and a growing set of libraries for all industry sectors. With one download every 170 seconds, it is built for reliability, accessibility and ease of use.

FreeRTOS runs several tasks by calling a tick function at regular short intervals. At each tick the kernel switches tasks according to priority, using round-robin scheduling between tasks of equal priority. The usual interval is 1 to 10 ms, driven by an interrupt from a hardware timer. The interval is often changed to suit an application.

### Task states

![The FreeRTOS task state machine: Ready, Running, Blocked and Suspended](/images/exp8/task-states.png)

*Full task state machine.*

| State | Meaning |
| --- | --- |
| Running | The task is executing and using the processor. With one core, only one task can be Running at a time. |
| Ready | The task can run (it is not Blocked or Suspended), but a task of equal or higher priority is Running instead. |
| Blocked | The task is waiting for a time event or an external event. For example, a task that calls `vTaskDelay()` blocks until the delay ends. A task can also block on a queue, semaphore, event group or notification. A blocked task usually has a timeout, after which it unblocks even if the event has not happened. A blocked task uses no processing time and cannot be chosen to run. |
| Suspended | Like Blocked, the task cannot be chosen to run. But a suspended task has no timeout. It enters the Suspended state only through `vTaskSuspend()` and leaves it only through `vTaskResume()`. |

### The idle task

The kernel always creates one task, the **idle task**. It runs at the lowest priority (zero) when no other task is ready. As soon as another task is ready, the idle task is preempted.

### Inter-task communication

FreeRTOS supports these techniques for communication between tasks:

- Queues.
- Binary semaphores.
- Counting semaphores.
- Mutexes.
- Recursive mutexes.

### Task functions

A task is a C function. It must return `void` and take a `void` pointer parameter:

```cpp
void ATaskFunction(void *pvParameters)
```

Each task is a small program of its own. It:

- has an entry point,
- normally runs forever inside an infinite loop,
- has its own stack,
- does not exit.

If a task is no longer needed, delete it explicitly.

### Creating a task

`xTaskCreatePinnedToCore()` creates a task and pins it to one core:

```cpp
BaseType_t xTaskCreatePinnedToCore(
    TaskFunction_t pvTaskCode,      // Pointer to the task function
    const char * const pcName,      // Descriptive name of the task
    const uint32_t usStackDepth,    // Stack size in bytes (ESP32)
    void *pvParameters,             // Parameters passed to the task
    UBaseType_t uxPriority,         // Task priority
    TaskHandle_t *pxCreatedTask,    // Handle to the created task
    const BaseType_t xCoreID        // Core to pin the task to (0 or 1)
);
```

| Parameter | Meaning |
| --- | --- |
| `pvTaskCode` | The function that implements the task. Give just the function name, without parentheses. |
| `pcName` | A name for the task. It is used only for debugging and does not affect how the task runs. |
| `usStackDepth` | The size of the task stack, allocated when the task is created. Common values on the ESP32 are 2048 or 4096. |
| `pvParameters` | Data to pass to the task when it starts. Use `NULL` if the task needs none. |
| `uxPriority` | The priority of the task, from 0 (lowest) to `configMAX_PRIORITIES-1` (highest). |
| `pxCreatedTask` | A handle to the created task, used later to control or delete the task. Can be `NULL` if you do not need it. |
| `xCoreID` | ESP32-specific. The core to pin the task to: 0 for Core 0, 1 for Core 1. |

::: info Stack size units
Standard FreeRTOS gives the stack size in words, but the ESP32 version gives it in bytes.
:::

## Procedure

### Part 1: Producer-consumer task communication

Create two tasks that communicate through a queue and run on different cores.

- **Producer task:** increments a number every 500 ms and sends it to a queue.
- **Consumer task:** reads numbers from the queue and prints them to the Serial Monitor at once.
- The producer is pinned to Core 0. The consumer is pinned to Core 1.

No external hardware is needed. Both tasks print the number of the core they run on, from `xPortGetCoreID()`.

<<< @/snippets/exp8/producer_consumer.ino{cpp}

1. Build the code in `producer_consumer.ino` and upload it to the ESP32.
2. Open the Serial Monitor at 115200 baud.
3. Watch the "Produced" and "Consumed" lines and the core number on each.

<Checklist id="part1" title="Part 1 checklist">

- Does a new "Produced" line appear about every 500 ms?
- Does each "Consumed" line show the same number as the "Produced" line before it?
- Can you see that the producer prints Core 0 and the consumer prints Core 1?

</Checklist>

### Part 2: LED blinking on dual-core tasks

Create two tasks that blink two LEDs at different rates.

- **LED1 task:** blinks LED1 every 300 ms (Core 0).
- **LED2 task:** blinks LED2 every 500 ms (Core 1).

| Component pin | Board pin |
| --- | --- |
| LED1 anode, through a resistor | GPIO2 |
| LED2 anode, through a resistor | GPIO15 |
| LED1 and LED2 cathodes | GND |

<<< @/snippets/exp8/led_dual_core.ino{cpp}

1. Wire the two LEDs as in the table.
2. Upload the code in `led_dual_core.ino`.
3. Watch both LEDs blink.

<Checklist id="part2" title="Part 2 checklist">

- Does LED1 blink at a different rate from LED2?
- Do the two LEDs keep their own rate without disturbing each other?

</Checklist>

### Part 3: Ultrasonic sensor with LED indicator

Measure distance with an HC-SR04 and show it with three LEDs.

- **Ultrasonic task:** measures the distance every 200 ms and sends it to a queue (Core 0).
- **LED task:** reads the distance from the queue and lights (Core 1):
  - the red LED if the distance is below 10 cm,
  - the yellow LED if the distance is 10 cm or more and below 20 cm,
  - the green LED if the distance is 20 cm or more.

| Component pin | Board pin |
| --- | --- |
| HC-SR04 TRIG | GPIO5 |
| HC-SR04 ECHO | GPIO18 |
| Red LED anode, through a resistor | GPIO14 |
| Yellow LED anode, through a resistor | GPIO12 |
| Green LED anode, through a resistor | GPIO13 |
| LED cathodes | GND |
| HC-SR04 VCC and GND | Power and GND of the board |

::: warning
The ESP32 GPIO pins are not 5 V tolerant, as the pinout in Figure 1 says. Check the voltage of the HC-SR04 ECHO signal before you connect it to GPIO18.
:::

<<< @/snippets/exp8/ultrasonic_led.ino{cpp}

1. Wire the sensor and the three LEDs as in the table.
2. Upload the code in `ultrasonic_led.ino`.
3. Move your hand toward and away from the sensor.

<Checklist id="part3" title="Part 3 checklist">

- Does the red LED light when the object is closer than 10 cm?
- Does the yellow LED light between 10 cm and 20 cm?
- Does the green LED light at 20 cm or more?

</Checklist>

### Part 4: Button, ultrasonic sensor and alert LED

Share sensor data between two tasks with a critical section.

- **Sensor task (Core 0):** reads the button state and the ultrasonic distance every 200 ms. It stores both values in shared variables protected by a mutex. If the button is pressed, the distance reading is ignored (set to -1).
- **Logic task (Core 1):** turns on the alert LED if the button is not pressed and the distance is below 15 cm. It also prints the button state and the distance to the Serial Monitor every 200 ms.

| Component pin | Board pin |
| --- | --- |
| HC-SR04 TRIG | GPIO5 |
| HC-SR04 ECHO | GPIO18 |
| Button, one side | GPIO4 |
| Button, other side | GND |
| Alert LED anode, through a resistor | GPIO2 |
| Alert LED cathode | GND |
| HC-SR04 VCC and GND | Power and GND of the board |

The button input uses the internal pull-up resistor (`INPUT_PULLUP`). The pin reads LOW when the button is pressed.

<<< @/snippets/exp8/button_ultrasonic_alert.ino{cpp}

1. Wire the sensor, the button and the LED as in the table.
2. Upload the code in `button_ultrasonic_alert.ino`.
3. Open the Serial Monitor at 115200 baud.
4. Move an object closer than 15 cm, then press the button.

<Checklist id="part4" title="Part 4 checklist">

- Does the alert LED light when the button is released and the object is closer than 15 cm?
- Does the alert LED stay off while the button is pressed?
- Can you see `BTN` and `Distance` printed about every 200 ms?

</Checklist>

### Part 5: Button, LDR, potentiometer and dual-core LEDs

Control two LEDs from two analog sensors and a button.

**Blink LED task (Core 0)**

- Controls a blinking LED on pin 2.
- The blink speed changes with the LDR (light sensor) reading.
- The button on pin 4 turns the blinking off. The button interrupt toggles the blinking each time it is pressed.
- Runs continuously and uses a delay that depends on the ambient light.

**PWM LED task (Core 1)**

- Controls a PWM LED on pin 15.
- Reads a potentiometer on pin 35 and maps the value to the PWM duty (the brightness).
- Updates the LED brightness every 50 ms.

| Component pin | Board pin |
| --- | --- |
| Blink LED anode, through a resistor | GPIO2 |
| PWM LED anode, through a resistor | GPIO15 |
| LED cathodes | GND |
| LDR in a voltage divider, divider output | GPIO34 |
| Potentiometer wiper | GPIO35 |
| Potentiometer ends | 3V3 and GND |
| Button, one side | GPIO4 |
| Button, other side | 3V3 |
| Pull-down resistor | GPIO4 to GND |

The button pin is a plain `INPUT`, so it needs the external pull-down resistor; without it the pin floats and the interrupt fires at random.

<<< @/snippets/exp8/button_ldr_pot.ino{cpp}

1. Wire the LEDs, the LDR, the potentiometer and the button as in the table.
2. Upload the code in `button_ldr_pot.ino`.
3. Cover the LDR, then uncover it.
4. Turn the potentiometer.
5. Press the button.

<Checklist id="part5" title="Part 5 checklist">

- Does the blink speed of the LED on pin 2 change with the light on the LDR?
- Does the brightness of the LED on pin 15 follow the potentiometer?
- Does a button press stop the blinking, and does the next press start it again?

</Checklist>
