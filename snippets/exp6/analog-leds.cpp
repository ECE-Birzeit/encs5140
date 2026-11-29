#include "mbed.h"

BusOut ledout(LED1, LED2, LED3, LED4);
AnalogIn ain(p19);

int main() {
    float e = ain.read();
    while (1) {
        e = ain.read();
        if (e < 0.1)       { ledout = 0; }
        else if (e < 0.2)  { ledout = 1; }
        else if (e < 0.3)  { ledout = 2; }
        else if (e < 0.4)  { ledout = 3; }
        else if (e < 0.5)  { ledout = 4; }
        else if (e < 0.6)  { ledout = 5; }
        else if (e < 0.7)  { ledout = 6; }
        else if (e < 0.8)  { ledout = 7; }
        else if (e < 0.9)  { ledout = 8; }
        else if (e <= 1.0) { ledout = 9; }
    }
}
