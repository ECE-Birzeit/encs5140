#include "mbed.h"

AnalogIn analog_pin(p19); // Analog input on p19 (the LPC1768's analog pins are p15 to p20)

int main() {
    while (true) {
        float voltage = analog_pin.read() * 3.3f; // read() gives 0.0 to 1.0 of the 3.3 V reference
        printf("Voltage: %.2f V\n", voltage); // Print the voltage value
        wait(1); // Wait for 1 second
    }
}
