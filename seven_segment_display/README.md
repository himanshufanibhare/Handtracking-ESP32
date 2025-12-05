# Seven Segment Display Project

This project counts the number of fingers raised and displays the count on a seven-segment display via Arduino.

## Files:
- `seven_seg.py` - Main script that detects raised fingers and sends count to Arduino
- `passdata.py` - Simple test script for sending manual data to Arduino
- `handtrackingmodule.py` - Custom hand tracking module using MediaPipe

## How it works:
1. Uses webcam to detect hand landmarks
2. Counts the number of raised fingers (0-5)
3. Displays the count on screen and sends to Arduino
4. Arduino displays the number on seven-segment display

## Requirements:
- OpenCV
- MediaPipe
- pySerial (for Arduino communication)

## Hardware:
- Arduino with seven-segment display circuit
- COM port connection (currently set to COM3)

## Finger Detection Logic:
- Thumb: Compares tip position with previous landmark
- Other fingers: Compares tip position with landmark 2 positions back