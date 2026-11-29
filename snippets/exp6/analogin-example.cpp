#include "mbed.h"

AnalogIn analog_pin(A0); // Create an analog input on pin A0

int main() {
    while (true) {
        float voltage = analog_pin.read(); // Read the voltage (0.0 to 1.0)
        printf("Voltage: %.2f\n", voltage); // Print the voltage value
        wait(1); // Wait for 1 second
    }
}
