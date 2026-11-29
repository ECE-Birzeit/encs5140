#define LED_PIN 7   // LED (see the circuit)

void setup() {
  pinMode(LED_PIN, OUTPUT);
  // TODO [1]: Setup the Serial at 9600 Baud
}

void loop() {
  /* Check if data has been sent from the other Arduino: */
  if (Serial.available()) {
    // TODO [2]: Check if 1 is sent, and turn on the LED if yes.
  }
}
