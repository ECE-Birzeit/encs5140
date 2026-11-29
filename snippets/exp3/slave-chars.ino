// slave side code
#include <Wire.h>

void setup() {
  Wire.begin(2);                  // join i2c bus with address #2
  Wire.onRequest(requestEvent);   // register event
  Serial.begin(9600);             // start serial for output
}

void loop() {
  delay(100);
}

// function that executes whenever the master requests data
// this function is registered as an event, see setup()
void requestEvent() {
  static char c = '0';
  Wire.write(c++);
  if (c > 'z')
    c = '0';
}
