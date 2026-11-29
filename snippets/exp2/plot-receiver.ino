int readPin = 7;

void setup() {
  // Begin the Serial at 19200 Baud
  Serial.begin(19200);
  pinMode(readPin, INPUT);
}

void loop() {
  Serial.println(digitalRead(readPin));
}
