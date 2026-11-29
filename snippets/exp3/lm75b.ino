// Simple code for the LM75B, simply prints temperature via serial
#include <Wire.h>

int LM75BAddress = 0x00;   // TODO: replace with the LM75B's 7-bit I2C address

void setup() {
  Serial.begin(9600);
  Wire.begin();            // communication start
}

void loop() {
  float celsius = getTemperature();
  Serial.print("Celsius: ");
  Serial.println(celsius);

  float fahrenheit = (1.8 * celsius) + 32;
  Serial.print("Fahrenheit: ");
  Serial.println(fahrenheit);

  delay(200);              // just here to slow down the output. You can remove this
}

float getTemperature() {
  Wire.requestFrom(LM75BAddress, 2);

  byte MSB = Wire.read();
  byte LSB = Wire.read();

  // it's a 12 bit int, using two's complement for negative
  int TemperatureSum = ((MSB << 8) | LSB) >> 4;

  float celsius = TemperatureSum * 0.0625;
  return celsius;
}
