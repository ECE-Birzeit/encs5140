void setup() {
  // Setup the Serial at 300 Baud
  Serial.begin(300);
}

void loop() {
  Serial.write('A');   // Write the character A => will be transmitted as Byte [41H]
  delay(500);
}
