#include <Wire.h>
#include <Adafruit_GFX.h>
#include <Adafruit_SSD1306.h>
#include <ArduinoJson.h>

#define SCREEN_WIDTH 128
#define SCREEN_HEIGHT 64
#define OLED_RESET 4

Adafruit_SSD1306 display(SCREEN_WIDTH, SCREEN_HEIGHT, &Wire, OLED_RESET);

void setup() {
  Serial.begin(9600);
  
  // Initialize OLED display
  if(!display.begin(SSD1306_SWITCHCAPVCC, 0x3C)) {
    Serial.println(F("SSD1306 allocation failed"));
    for(;;);
  }
  
  // Clear display
  display.clearDisplay();
  display.setTextSize(1);
  display.setTextColor(SSD1306_WHITE);
  display.setCursor(0, 0);
  display.println("Air Drawing Ready!");
  display.display();
  delay(2000);
  display.clearDisplay();
  display.display();
}

void loop() {
  if (Serial.available()) {
    String jsonString = Serial.readStringUntil('\n');
    
    // Parse JSON
    DynamicJsonDocument doc(1024);
    DeserializationError error = deserializeJson(doc, jsonString);
    
    if (error) {
      Serial.print("JSON parsing failed: ");
      Serial.println(error.c_str());
      return;
    }
    
    int x = doc["x"];
    int y = doc["y"];
    bool draw = doc["draw"];
    
    // Handle special commands
    if (x == -1 && y == -1) {
      // Clear screen command
      display.clearDisplay();
      display.display();
      Serial.println("Screen cleared");
      return;
    }
    
    // Ensure coordinates are within bounds
    x = constrain(x, 0, SCREEN_WIDTH - 1);
    y = constrain(y, 0, SCREEN_HEIGHT - 1);
    
    if (draw) {
      // Draw pixel or small circle
      display.fillCircle(x, y, 1, SSD1306_WHITE);
      Serial.print("Drawing at: ");
      Serial.print(x);
      Serial.print(", ");
      Serial.println(y);
    } else {
      // Erase (draw black circle)
      display.fillCircle(x, y, 3, SSD1306_BLACK);
      Serial.print("Erasing at: ");
      Serial.print(x);
      Serial.print(", ");
      Serial.println(y);
    }
    
    display.display();
  }
}

/* 
WIRING INSTRUCTIONS:
OLED Display (SSD1306) to Arduino:
- VCC -> 5V or 3.3V
- GND -> GND  
- SDA -> A4 (on Arduino Uno)
- SCL -> A5 (on Arduino Uno)

REQUIRED LIBRARIES:
1. Adafruit SSD1306
2. Adafruit GFX Library
3. ArduinoJson

Install via Arduino IDE Library Manager
*/