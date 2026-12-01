#include <Arduino.h>
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"

// Define pins
#define TRIG 5
#define ECHO 18
#define LED_R 14
#define LED_Y 12
#define LED_G 13

QueueHandle_t q;

// Function to measure distance using HC-SR04
float measure_distance()
{
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);

  // Wait for echo start. Give up after 30 ms (no sensor, or nothing in range):
  // a loop with no way out would freeze this task.
  int64_t wait_start = micros();
  while (digitalRead(ECHO) == LOW)
    if (micros() - wait_start > 30000) return -1;

  // Record start time
  int64_t start = micros();

  // Wait for echo end (at most 30 ms, about 5 m)
  while (digitalRead(ECHO) == HIGH)
    if (micros() - start > 30000) return -1;

  // Record end time
  int64_t end = micros();

  // Calculate distance in cm
  return (end - start) * 0.0343 / 2.0;
}

// Task to continuously measure distance
void ultrasonic_task(void *pv)
{
  float d;
  while (true)
  {
    d = measure_distance();                // Measure distance
    xQueueSend(q, &d, 0);                  // Send distance to queue
    vTaskDelay(pdMS_TO_TICKS(200));        // Delay 200 ms
  }
}

// Task to control LEDs based on distance
void led_task(void *pv)
{
  float d;
  while (true)
  {
    if (xQueueReceive(q, &d, portMAX_DELAY)) // Receive distance from queue
    {
      digitalWrite(LED_R, d >= 0 && d < 10);   // Red if distance < 10 cm (-1: no reading, all off)
      digitalWrite(LED_Y, d >= 10 && d < 20);  // Yellow if 10 <= distance < 20 cm
      digitalWrite(LED_G, d >= 20);            // Green if distance >= 20 cm
    }
  }
}

void setup()
{
  Serial.begin(115200);
  delay(1000);

  // Initialize pins
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
  pinMode(LED_R, OUTPUT);
  pinMode(LED_Y, OUTPUT);
  pinMode(LED_G, OUTPUT);

  // Create queue to hold distance measurements
  q = xQueueCreate(5, sizeof(float));

  // Create ultrasonic task pinned to Core 0
  xTaskCreatePinnedToCore(ultrasonic_task, "Ultrasonic_Task", 4096, NULL, 4, NULL, 0);

  // Create LED task pinned to Core 1
  xTaskCreatePinnedToCore(led_task, "LED_Task", 4096, NULL, 3, NULL, 1);
}

void loop()
{
  // Nothing needed here; tasks run independently
}
