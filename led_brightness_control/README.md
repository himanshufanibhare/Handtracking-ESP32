# LED Brightness Control Project

This project uses hand tracking to control LED brightness based on the distance between thumb and index finger.

## Files:
- `fade_led.py` - Main script that detects hand gestures and calculates brightness based on finger distance
- `handtrackingmodule.py` - Custom hand tracking module using MediaPipe

## How it works:
1. Uses webcam to detect hand landmarks
2. Calculates distance between thumb tip and index finger tip
3. Maps the distance to brightness values (0-255)
4. Sends brightness data to Arduino via serial communication

## Requirements:
- OpenCV
- MediaPipe
- NumPy
- pySerial (for Arduino communication)

## Hardware:
- Arduino with LED circuit
- COM port connection (currently set to COM3)