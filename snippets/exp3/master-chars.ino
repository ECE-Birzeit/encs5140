// master side code
#include <Wire.h>

void setup() {
  Wire.begin();          // join i2c bus (address optional for master)
  Serial.begin(9600);    // start serial for output
  Serial.print("master sleeping...");
  delay(2000);
  Serial.println("go");
}

void loop() {
  Wire.requestFrom(2, 1);    // request 1 byte from slave device #2
  while (Wire.available()) {
    char c = Wire.read();    // receive a byte as character
    Serial.print(c);         // print the character
  }
  delay(100);
}
