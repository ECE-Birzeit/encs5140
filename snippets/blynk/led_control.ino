#define BLYNK_PRINT Serial
#define BLYNK_TEMPLATE_ID "YOUR_TEMPLATE_ID"
#define BLYNK_TEMPLATE_NAME "LEDControl"
#define BLYNK_AUTH_TOKEN "YOUR_AUTH_TOKEN"

// Include the library files
#include <WiFi.h>
#include <WiFiClient.h>
#include <BlynkSimpleEsp32.h>

// Enter your Auth token
char auth[] = BLYNK_AUTH_TOKEN;

// Enter your WiFi SSID and password
char ssid[] = "YOUR_HOTSPOT_NAME";
char pass[] = "YOUR_HOTSPOT_PASSWORD";

// Define LED pin
const int ledPin = 2;

// Virtual LCD widget on V0
WidgetLCD lcd(V0);

void setup() {
  // Debug console
  Serial.begin(9600);

  // Configure LED pin as output
  pinMode(ledPin, OUTPUT);

  // Start Blynk
  Blynk.begin(auth, ssid, pass, "blynk.cloud", 80);
}

// Function to handle the virtual button on V1
BLYNK_WRITE(V1) {
  int buttonState = param.asInt(); // Read button state (0 or 1)

  if (buttonState == 1) {
    // Turn LED ON
    digitalWrite(ledPin, HIGH);
    lcd.print(0, 0, "LED State: ");
    lcd.print(0, 1, "ON ");   // the space covers the last F of "OFF"
  } else {
    // Turn LED OFF
    digitalWrite(ledPin, LOW);
    lcd.print(0, 0, "LED State: ");
    lcd.print(0, 1, "OFF");
  }
}

void loop() {
  // Run Blynk process
  Blynk.run();
}
