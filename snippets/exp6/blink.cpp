#include "mbed.h"

DigitalOut led(LED1);

int main() {
    while (true) {
        led = 1;     // Turn LED on
        wait(0.5);   // Wait for 0.5 sec
        led = 0;     // Turn LED off
        wait(0.5);   // Wait for 0.5 sec
    }
}
