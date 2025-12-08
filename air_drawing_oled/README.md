# Air Drawing OLED Project

Real-time air drawing application that tracks hand gestures to create drawings in mid-air and displays them on an Arduino-connected OLED screen.

## 🎯 Overview

This project uses computer vision to track finger movements and translate them into drawing commands. Users can draw in the air using their index finger, erase with two fingers, and clear the screen with all five fingers. The drawing data is sent to an Arduino which displays the artwork on a 128x64 OLED screen in real-time.

## 📁 Files

- `air_drawing.py` - Main Python script for hand tracking and air drawing
- `arduino_oled_display.ino` - Arduino code for OLED display control
- `handtrackingmodule.py` - Hand tracking module using MediaPipe
- `README.md` - Project documentation

## ✨ Features

### Drawing Controls
- **Index finger up**: Drawing mode - creates lines as you move your finger
- **Index + Middle finger up**: Eraser mode - removes content where you point
- **All 5 fingers up**: Clear screen - erases entire canvas

### Visual Feedback
- Real-time drawing preview on computer screen
- Mode indicators (Drawing/Ready/Erase)
- FPS counter for performance monitoring
- Color-coded finger detection

### OLED Display
- 128x64 pixel resolution
- Real-time drawing synchronization
- Coordinate mapping from camera to OLED space
- JSON-based communication protocol

## 🛠️ Requirements

### Python Dependencies
```bash
pip install opencv-python mediapipe numpy pyserial
```

### Arduino Libraries
Install via Arduino IDE Library Manager:
- Adafruit SSD1306
- Adafruit GFX Library  
- ArduinoJson

## 🔧 Hardware Setup

### Components Needed
- Arduino Uno/Nano
- SSD1306 OLED Display (128x64)
- Jumper wires
- Breadboard
- USB cable

### Wiring Connections
```
OLED Display -> Arduino
VCC -> 5V or 3.3V
GND -> GND
SDA -> A4 (Arduino Uno)
SCL -> A5 (Arduino Uno)
```

## 🚀 Setup Instructions

### 1. Arduino Setup
1. Connect OLED display according to wiring diagram
2. Install required Arduino libraries
3. Upload `arduino_oled_display.ino` to your Arduino
4. Note the COM port (e.g., COM3)

### 2. Python Setup
1. Install required Python packages
2. Update COM port in `air_drawing.py` (line 8)
3. Uncomment Arduino communication lines when ready

### 3. Running the Project
```bash
cd air_drawing_oled
python air_drawing.py
```

## 🎮 How to Use

1. **Start the application** - Run the Python script
2. **Position your hand** - Hold hand in front of camera
3. **Draw** - Raise index finger and move to draw
4. **Erase** - Raise index and middle finger to erase
5. **Clear** - Raise all five fingers to clear screen
6. **Quit** - Press 'q' to exit

## 🔧 Configuration

### Camera Settings
- Adjust `detectionCon` in code for hand detection sensitivity
- Modify `brushThickness` and `eraserThickness` for drawing tools
- Change `drawColor` for different drawing colors

### OLED Mapping
- Coordinates are automatically mapped from camera resolution to 128x64 OLED
- Adjust mapping function if using different display size

### Communication Protocol
Drawing data is sent as JSON:
```json
{
  "x": 64,
  "y": 32, 
  "draw": true
}
```

Special commands:
- `{"x": -1, "y": -1, "draw": false}` - Clear screen

## 🎯 Applications

- Interactive art installations
- Educational demonstrations
- Digital whiteboard systems
- Gesture-based interfaces
- Creative expression tools

## 🔍 Troubleshooting

### Common Issues
- **No hand detection**: Ensure good lighting and clear background
- **Arduino not responding**: Check COM port and connection
- **Laggy performance**: Reduce camera resolution or detection confidence
- **OLED not working**: Verify wiring and I2C address (0x3C)

### Performance Tips
- Use good lighting for better hand detection
- Keep hand at appropriate distance from camera
- Ensure stable camera position
- Close other camera applications

## 📈 Future Enhancements

- Multi-color drawing support
- Shape recognition and auto-correction
- Drawing save/load functionality
- Multiple hand tracking
- Gesture shortcuts for tools
- Wireless communication (ESP32)

Perfect for makers interested in combining computer vision, hand tracking, and Arduino for creative interactive projects!