#include <Arduino.h>
#include "freertos/FreeRTOS.h"
#include "freertos/task.h"
#include "freertos/queue.h"

// Declare a queue handle
QueueHandle_t q;

// Producer task function
void producer(void *pv)
{
  int x = 0;
  while (true)
  {
    x++;                                   // Increment value to produce
    xQueueSend(q, &x, portMAX_DELAY);      // Send value to the queue
    Serial.printf("Produced: %d (Core %d)\n", x, xPortGetCoreID()); // Print produced value and core
    vTaskDelay(pdMS_TO_TICKS(500));        // Delay 500 ms
  }
}

// Consumer task function
void consumer(void *pv)
{
  int v;
  while (true)
  {
    xQueueReceive(q, &v, portMAX_DELAY);   // Receive value from the queue
    Serial.printf("Consumed: %d (Core %d)\n", v, xPortGetCoreID()); // Print consumed value and core
  }
}

void setup()
{
  Serial.begin(115200);                    // Initialize Serial communication
  delay(1000);                             // Give time for Serial monitor to start

  // Create a queue with 10 elements, each of size int
  q = xQueueCreate(10, sizeof(int));

  // Create producer task pinned to Core 0
  xTaskCreatePinnedToCore(producer, "producer", 2048, NULL, 3, NULL, 0);
  // Create consumer task pinned to Core 1
  xTaskCreatePinnedToCore(consumer, "consumer", 2048, NULL, 3, NULL, 1);
}

void loop()
{
  // Nothing needed here, tasks run independently
}
