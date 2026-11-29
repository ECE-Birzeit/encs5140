#include "mbed.h"
#include "TextLCD.h"

PwmOut myled(LED1);
TextLCD lcd(p28, p27, p26, p25, p24, p23); // rs, e, d4-d7

int main() {
    while (1) {
        lcd.cls();
        myled = myled + 0.10;
        lcd.printf("LED is now %.2f", myled.read());
        wait(0.2);

        if (myled >= 1.0) {
            myled = 0;
        }
    }
}
