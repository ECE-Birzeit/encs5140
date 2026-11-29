#include "mbed.h"
#include "TextLCD.h"

Serial pc(USBTX, USBRX);
TextLCD lcd(p28, p27, p26, p25, p24, p23);

int main() {
    pc.baud(115200);
    pc.printf("Hello World!\n");
    while (1) {
        if (pc.readable()) {
            char c = pc.getc();
            if (c == '0') {
                lcd.printf("Write your message");
            }
        }
    }
}
