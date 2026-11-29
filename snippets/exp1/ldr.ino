/* Photocell simple testing sketch.
   Connect one end of the photocell to 5V, the other end to Analog 0.
   Then connect one end of a 10K resistor from Analog 0 to ground.
   Connect LED from pin 11 through a resistor to ground.
   For more information see www.ladyada.net/learn/sensors/cds.html
*/

int photocellPin = 0;   // the cell and 10K pulldown are connected to A0
int photocellReading;   // the analog reading from the sensor divider
int LEDpin = 11;        // connect Red LED to pin 11 (PWM pin)
int LEDbrightness;

// TODO: choose the two limits from the readings you see in the Serial Monitor
const int DARK_LIMIT = 0;    // TODO: below this reading it is "Dark"
const int LIGHT_LIMIT = 0;   // TODO: below this reading it is "Light"

void setup(void) {
  // We'll send debugging information via the Serial monitor
  Serial.begin(9600);
}

void loop(void) {
  photocellReading = analogRead(photocellPin);

  Serial.print("Analog reading = ");
  Serial.print(photocellReading);   // the raw analog reading

  if (photocellReading < DARK_LIMIT) {
    Serial.println(" - Dark");
  } else if (photocellReading < LIGHT_LIMIT) {
    Serial.println(" - Light");
  } else {
    Serial.println(" - bright");
  }

  // LED gets brighter the darker it is at the sensor
  // that means we have to -invert- the reading from 0-1023 back to 1023-0
  photocellReading = 1023 - photocellReading;

  // now we have to map 0-1023 to 0-255 since that's the range analogWrite uses
  LEDbrightness = map(photocellReading, 0, 1023, 0, 255);
  analogWrite(LEDpin, LEDbrightness);

  delay(500);
}
