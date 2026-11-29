#include <Arduino.h>
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"

// Define LED pins
#define LED1 2
#define LED2 15

// Task for LED1 blinking
void led1_task(void *pv)
{
  while (true)
  {
    digitalWrite(LED1, HIGH);              // Turn LED1 ON
    vTaskDelay(pdMS_TO_TICKS(300));        // Wait 300 ms
    digitalWrite(LED1, LOW);               // Turn LED1 OFF
    vTaskDelay(pdMS_TO_TICKS(300));        // Wait 300 ms
  }
}

// Task for LED2 blinking
void led2_task(void *pv)
{
  while (true)
  {
    digitalWrite(LED2, HIGH);              // Turn LED2 ON
    vTaskDelay(pdMS_TO_TICKS(500));        // Wait 500 ms
    digitalWrite(LED2, LOW);               // Turn LED2 OFF
    vTaskDelay(pdMS_TO_TICKS(500));        // Wait 500 ms
  }
}

void setup()
{
  // Initialize Serial for debugging (optional)
  Serial.begin(115200);
  delay(1000);

  // Set LED pins as OUTPUT
  pinMode(LED1, OUTPUT);
  pinMode(LED2, OUTPUT);

  // Create LED1 task pinned to Core 0
  xTaskCreatePinnedToCore(led1_task, "LED1_Task", 2048, NULL, 2, NULL, 0);

  // Create LED2 task pinned to Core 1
  xTaskCreatePinnedToCore(led2_task, "LED2_Task", 2048, NULL, 2, NULL, 1);
}

void loop()
{
  // Nothing is needed here as tasks run independently
}
