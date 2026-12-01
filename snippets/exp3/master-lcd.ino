// master side code
#include <Wire.h>
#include <LiquidCrystal_I2C.h>

// set the LCD number of columns and rows
int lcdColumns = 16;
int lcdRows = 2;

// set LCD address, number of columns and rows
// if you don't know your display address, run an I2C scanner sketch
LiquidCrystal_I2C lcd(0x27, lcdColumns, lcdRows);

void setup() {
  Wire.begin();          // join i2c bus (address optional for master)
  Serial.begin(9600);    // start serial for output
  Serial.print("master sleeping...");
  delay(2000);
  Serial.println("go");

  // initialize LCD
  lcd.init();
  // turn on LCD backlight
  lcd.backlight();
}

void loop() {
  // request 2 bytes from slave device #50. requestFrom() waits for the
  // transfer and returns how many bytes arrived: 0 if the slave didn't answer.
  if (Wire.requestFrom(50, 2) != 2) {
    Serial.println("No answer from the slave");
    delay(1000);
    return;
  }
  int res;                   // result from I2C reading
  byte MSB = Wire.read();    /* receive a byte MSB (Wire.read() doesn't wait:
                                it returns a byte requestFrom() already received) */
  byte LSB = Wire.read();    /* receive a byte LSB */
  res = ((MSB << 8) | LSB);

  Serial.print("MSB = ");
  Serial.print(MSB);
  Serial.print(" , LSB = ");
  Serial.print(LSB);
  Serial.print(" , analog value = ");
  Serial.println(res);       // print the analog value

  // set cursor to first column, first row
  lcd.setCursor(0, 0);
  // print message
  lcd.print("Reading = ");
  lcd.print(res);
  delay(1000);
  lcd.clear();
}
