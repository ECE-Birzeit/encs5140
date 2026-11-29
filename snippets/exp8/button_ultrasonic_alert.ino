#include <Arduino.h>
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"

// Define pins
#define TRIG_PIN 5
#define ECHO_PIN 18
#define BTN_PIN 4
#define ALERT_LED 2

// Shared sensor data
volatile float distanceCM = 0;
volatile int buttonState = 0;

// Mutex for shared variables
portMUX_TYPE mux = portMUX_INITIALIZER_UNLOCKED;

float readUltrasonic() {
  digitalWrite(TRIG_PIN, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG_PIN, LOW);

  long duration = pulseIn(ECHO_PIN, HIGH, 30000);
  if (duration == 0) return -1;

  float distance = duration * 0.0343 / 2;
  return distance;
}

void TaskSensors(void *pv) {
  pinMode(TRIG_PIN, OUTPUT);
  pinMode(ECHO_PIN, INPUT);

  while (1) {
    // The button connects BTN_PIN to GND, so a press reads LOW.
    // Invert it so that btn is 1 when the button is pressed.
    int btn = !digitalRead(BTN_PIN);

    float dist;
    if (btn) {
      dist = -1; // Ignore distance if button is pressed
    } else {
      dist = readUltrasonic();
    }

    // Update shared variables safely
    portENTER_CRITICAL(&mux);
    buttonState = btn;
    distanceCM = dist;
    portEXIT_CRITICAL(&mux);

    vTaskDelay(200 / portTICK_PERIOD_MS);
  }
}

void TaskLogic(void *pv) {
  pinMode(ALERT_LED, OUTPUT);

  while (1) {
    float dist;
    int btn;

    // Read shared variables safely
    portENTER_CRITICAL(&mux);
    dist = distanceCM;
    btn = buttonState;
    portEXIT_CRITICAL(&mux);

    // Control alert LED based on button and distance
    if (!btn && dist > 0 && dist < 15) {
      digitalWrite(ALERT_LED, HIGH);
    } else {
      digitalWrite(ALERT_LED, LOW);
    }

    // Print values to Serial Monitor
    Serial.print("BTN: ");
    Serial.print(btn);
    Serial.print(" | Distance: ");
    Serial.print(dist);
    Serial.println(" cm");

    vTaskDelay(200 / portTICK_PERIOD_MS);
  }
}

void setup() {
  Serial.begin(115200);
  pinMode(BTN_PIN, INPUT_PULLUP);
  pinMode(ALERT_LED, OUTPUT);

  // Create FreeRTOS tasks pinned to separate cores
  xTaskCreatePinnedToCore(TaskSensors, "Sensors", 4096, NULL, 2, NULL, 0);
  xTaskCreatePinnedToCore(TaskLogic, "Logic", 4096, NULL, 2, NULL, 1);
}

void loop() {
  // Empty: FreeRTOS tasks are running independently
}
