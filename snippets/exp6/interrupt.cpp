#include "mbed.h"

InterruptIn button(p5);  // Interrupt on digital pushbutton input p5
DigitalOut led1(LED1);   // Digital output to LED1

void toggle();           // Function prototype

int main() {
    button.rise(&toggle); // Attach toggle function to the rising edge
}

void toggle() {
    led1 = !led1;
}
