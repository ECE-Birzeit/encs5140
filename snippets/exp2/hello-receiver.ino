void setup() {
  // Begin the Serial at 9600 Baud
  Serial.begin(9600);
}

void loop() {
  if (Serial.available()) {
    String data = Serial.readString();   // Read the serial data and store in var
    Serial.println(data);                // Print data on Serial Monitor
  }
}
