#include <Arduino.h>

// Pin definitions
#define BTN 4
#define LED_BLINK 2
#define LED_PWM 15
#define LDR_PIN 34   // LDR sensor
#define POT_PIN 35   // Potentiometer

// Global flag for button state
volatile bool enabled = true;

// Button interrupt
void IRAM_ATTR button_isr() {
  // The contacts bounce, so one press fires several interrupts:
  // accept only one per 200 ms.
  static unsigned long last = 0;
  if (millis() - last > 200) {
    enabled = !enabled; // Toggle LED enabled state
    last = millis();
  }
}

// Blink LED task
void blinkTask(void *pv) {
  pinMode(LED_BLINK, OUTPUT);

  while (true) {
    if (enabled) {
      int ldrValue = analogRead(LDR_PIN);
      int delayTime = ldrValue / 10 + 50;
      digitalWrite(LED_BLINK, HIGH);
      vTaskDelay(pdMS_TO_TICKS(delayTime));
      digitalWrite(LED_BLINK, LOW);
      vTaskDelay(pdMS_TO_TICKS(delayTime));
    } else {
      digitalWrite(LED_BLINK, LOW);
      vTaskDelay(pdMS_TO_TICKS(100));
    }
  }
}

// PWM LED task
void pwmTask(void *pv) {
  // On ESP32, analogWrite is mapped to ledc automatically
  pinMode(LED_PWM, OUTPUT);

  while (true) {
    int potValue = analogRead(POT_PIN);          // Read potentiometer
    int duty = map(potValue, 0, 4095, 0, 255);   // Map to 8-bit for analogWrite
    analogWrite(LED_PWM, duty);                  // Set PWM duty
    vTaskDelay(pdMS_TO_TICKS(50));
  }
}

void setup() {
  Serial.begin(115200);
  delay(1000);

  pinMode(BTN, INPUT);
  attachInterrupt(digitalPinToInterrupt(BTN), button_isr, RISING);

  analogReadResolution(12); // 12-bit ADC

  // Create FreeRTOS tasks pinned to cores
  xTaskCreatePinnedToCore(blinkTask, "BlinkTask", 2048, NULL, 2, NULL, 0);
  xTaskCreatePinnedToCore(pwmTask, "PWMTask", 2048, NULL, 1, NULL, 1);
}

void loop() {
  // Nothing needed here
}
