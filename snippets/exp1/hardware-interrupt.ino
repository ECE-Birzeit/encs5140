// Hardware interrupt example
int pin = 13;
volatile int state = LOW;

void setup() {
  pinMode(pin, OUTPUT);
  pinMode(2, INPUT_PULLUP);   // button between pin 2 and GND: HIGH released, LOW pressed
  attachInterrupt(digitalPinToInterrupt(2), blink, CHANGE);   // int.0 is pin 2
}

void loop() {
  digitalWrite(pin, state);
}

void blink() {
  // A button's contacts bounce for a few milliseconds, firing many interrupts.
  // Ignore any that come within 50 ms of the last accepted one.
  static unsigned long last = 0;
  if (millis() - last > 50) {
    state = !state;
    last = millis();
  }
}
