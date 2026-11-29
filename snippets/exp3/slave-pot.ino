// slave side code
#include <Wire.h>

void setup() {
  Wire.begin(50);                 // join i2c bus with address #50
  Wire.onRequest(requestEvent);   // register event
  Serial.begin(9600);             // start serial for output
}

void loop() {
  delay(100);
}

// function that executes whenever the master requests data
// this function is registered as an event, see setup()
void requestEvent() {
  int value = analogRead(A0);
  Wire.write(value >> 8);          // send the MSB
  Wire.write(value & 0x00ff);      // send the LSB
}
