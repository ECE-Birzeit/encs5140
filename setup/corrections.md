---
title: Code Corrections
short: Code Corrections
order: 9
outline: deep
description: The bugs found in the printed manual's example programs, and what this site's version changes in each.
---

# Code Corrections

The programs on this site are the printed manual's programs with these bugs fixed. Each fix changes only the faulty lines, so the programs still do what the manual describes. Programs that are meant to be fixed by students, such as the Experiment 6 interrupt example, are left as printed.

## Experiment 1: Arduino

| Program | Bug | Fix |
| --- | --- | --- |
| `hardware-interrupt.ino` | Pin 2 had no pull-up, so with a plain button the pin floats and the interrupt fires at random. The button's contact bounce also toggled the LED several times per press. | `INPUT_PULLUP` on pin 2 (button to GND), `digitalPinToInterrupt(2)`, and a 50 ms lockout in the interrupt routine. |

## Experiment 3: I²C

| Program | Bug | Fix |
| --- | --- | --- |
| `master-lcd.ino` | The comments said `Wire.read()` waits for a byte. It doesn't: it returns -1 when there is nothing, so a missing slave showed a wrong reading. | Checks that `requestFrom()` returned 2 bytes, and corrects the comments. |

## Experiment 6: Mbed

| Program | Bug | Fix |
| --- | --- | --- |
| `analogin-example.cpp` | Used `A0`, while the LPC1768's analog pins are `p15` to `p20`. It printed the 0 to 1 fraction from `read()` as a voltage. | Uses `p19` (the potentiometer, as in the other examples) and multiplies by 3.3 V. |

## Experiment 7: Raspberry Pi

| Program | Bug | Fix |
| --- | --- | --- |
| `pir_ldr_led.py` | Each test read the sensors again, so one loop made up to six slow readings and the tests could disagree. "No motion" with the light reading below the threshold matched no case, so the LED stayed on. The light reading looped forever if the LDR was disconnected. | Reads each sensor once per loop, adds an `else` that turns the LED off, and stops the light reading after 100,000 counts. |

## Experiment 8: FreeRTOS on the ESP32

| Program | Bug | Fix |
| --- | --- | --- |
| `ultrasonic_led.ino` | The echo loops had no timeout: with no echo the task froze, and the ESP32's watchdog reset the board. | Gives up after 30 ms and returns -1, which turns all three LEDs off. |
| `button_ldr_pot.ino` | Contact bounce toggled the blinking several times per press. | A 200 ms lockout in the interrupt routine. |

## Blynk

| Program | Bug | Fix |
| --- | --- | --- |
| `led_control.ino` | Writing "ON" over "OFF" left "ONF" on the LCD widget. | Writes "ON " with a trailing space. |

## Experiment 9: Processes and IPC

| Program | Bug | Fix |
| --- | --- | --- |
| `fifoserver.c` | Didn't check `fopen` or `fgets`. A client that closed the FIFO without writing made the server print a buffer that was never filled. | Checks both and prints only what was received. |

## Experiment 10: Semaphores and shared memory

| Program | Bug | Fix |
| --- | --- | --- |
| `semaphore_p1.c`, `semaphore_p2.c` | P1 called `sem_init` on a semaphore from `sem_open`, which is undefined. The semaphore was never removed, so each run left it one higher and from the second run P1 no longer waited for P2. | P1 removes any old semaphore, creates it at 0 and removes it when done. P2 opens it without `O_CREAT`, so it reports an error if P1 isn't running. |
| `read_sem.c`, `write_sem.c` | Each program set the semaphore to 1 when it started, which releases the lock if the other program is holding it. `read_sem` printed an extra empty line (the `while (!feof())` loop), and both read words with an unlimited `%s`. `read_sem` also spun at full CPU. | Only the program that creates the semaphore sets it. The word loop stops on `fscanf`'s result, `%127s` limits the length, and `read_sem` checks the file once a second. |
| `producer.c`, `consumer.c` | A sleep time of 0 or 20 made `rand() % sleep_limit` divide by zero. The consumer's `while (i)` never counted down. | `sleep_limit` is at least 1; the consumer uses `while (i--)` like the producer. |
| `shm_sem_protect.c`, `shm_sem_sync.c` | The child set the shared value to 1000 after `fork()`, so the parent could change it first and have its change overwritten. | Sets it before `fork()`. |

## Experiment 11: Threads and sockets

| Program | Bug | Fix |
| --- | --- | --- |
| `tcp_server.c` | `SO_REUSEADDR \| SO_REUSEPORT` combined two option numbers as if they were flags. On Linux that sets only `SO_REUSEPORT`. | One `setsockopt` call per option. |
| `tcp_client.c` | Ended the text at the end of the buffer instead of after the bytes received. | Uses `recv`'s return value. |
| `tcp_upper_server.c`, `udp_upper_server.c` | `bind` wasn't checked. With the port still in use, the TCP server listened on a random port and the UDP server waited forever. | Checks `bind`, and the TCP server sets `SO_REUSEADDR` so it can restart at once. |
| `tcp_upper_client.c` | When the server closed the connection or input ended (Ctrl+D), the client looped forever on the old message. | Stops on either. |
| `udp_server.c`, `udp_client.c` | `buffer[n] = '\0'` wrote one byte past the buffer for a full 1024-byte message, and at index -1 if `recvfrom` failed. | Receives at most 1023 bytes and checks for errors. |
