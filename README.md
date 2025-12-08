# Hand Tracking Projects Collection

A comprehensive computer vision project suite featuring MediaPipe-powered hand tracking with Arduino integration for interactive hardware control.

## 🎯 Overview

This repository contains three main projects that demonstrate real-time hand gesture recognition and hardware communication. The collection showcases practical applications of computer vision in controlling physical devices through intuitive hand movements.

## 📁 Project Structure

```
hand_tracking/
├── led_brightness_control/     # LED brightness control via finger distance
├── seven_segment_display/      # Finger counting with Arduino display
├── air_drawing_oled/           # Air drawing with OLED display
└── examples/                   # Basic hand tracking examples
```

## 🚀 Projects

### LED Brightness Control
Controls LED intensity by measuring the distance between thumb and index finger. Features real-time gesture detection with visual feedback circles and smooth brightness mapping (0-255). Perfect for ambient lighting control and gesture-based interfaces.

**Key Features:**
- Distance-based brightness mapping
- Real-time visual feedback
- Arduino serial communication
- Smooth gesture recognition

### Seven Segment Display Control
Advanced finger counting system that accurately detects raised fingers (0-5) and displays the count on Arduino-connected seven-segment displays. Includes robust finger detection algorithms and manual testing utilities.

**Key Features:**
- Accurate finger detection (0-5 fingers)
- Seven-segment display output
- Real-time counting algorithm
- Manual data testing utility

### Air Drawing OLED
Interactive air drawing application that tracks hand gestures to create drawings in mid-air and displays them on an Arduino-connected OLED screen. Draw with your index finger, erase with two fingers, and clear with all five fingers.

**Key Features:**
- Real-time air drawing with finger tracking
- 128x64 OLED display output
- Multi-gesture controls (draw, erase, clear)
- Coordinate mapping and JSON communication
- Gesture smoothing for stable detection

### Example Scripts
Educational implementations including minimal MediaPipe setups, custom module usage demonstrations, and library testing utilities for learning and development.

## 🛠️ Technology Stack

- **Computer Vision**: OpenCV, MediaPipe
- **Hardware**: Arduino integration via serial communication
- **Programming**: Python 3.x with modular architecture
- **Libraries**: NumPy, pySerial

## 📋 Requirements

```bash
pip install opencv-python mediapipe numpy pyserial
```

## 🔧 Hardware Setup

- Arduino Uno/Nano
- LEDs and resistors (for brightness control project)
- Seven-segment display (for counting project)
- SSD1306 OLED Display 128x64 (for air drawing project)
- Breadboard and jumper wires
- USB cable for serial communication

## 🚀 Quick Start

1. Clone the repository
2. Install required Python packages: `pip install -r requirements.txt`
3. Connect Arduino hardware according to project schematics
4. Configure COM port settings in the Python scripts
5. Navigate to desired project folder and run the main script

## 💡 Key Features

- **Real-time Processing**: 30+ FPS hand tracking performance
- **Robust Detection**: Works effectively in various lighting conditions
- **Modular Design**: Reusable hand tracking module across projects
- **Hardware Integration**: Seamless Arduino communication protocols
- **Educational Focus**: Well-documented code with comprehensive examples

## 🎮 Applications

- Interactive installations and art projects
- Gesture-controlled lighting systems
- Educational computer vision projects
- IoT prototyping and smart home control
- Human-computer interaction research
- Air drawing and virtual whiteboard systems
- Touchless interfaces for public spaces

## 📖 Usage

Each project folder contains:
- Main Python script
- Hand tracking module
- Detailed README with specific instructions
- Arduino code examples (where applicable)

Navigate to individual project folders for detailed setup and usage instructions.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues, feature requests, or pull requests to improve the projects.

## 📄 License

This project is open source and available under the MIT License.

---

Perfect for makers, students, and developers interested in combining computer vision with hardware control for innovative interactive systems.