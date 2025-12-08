import cv2
import time
import handtrackingmodule as htm
import numpy as np
import serial
import json

# Arduino connection (uncomment when ready to use)
# arduinoData = serial.Serial("com3", 9600)

ptime = 0
cap = cv2.VideoCapture(0)
detector = htm.handDetector(detectionCon=0.8, trackCon=0.8)  # Increased confidence

# Drawing variables
drawColor = (255, 0, 255)  # Drawing color (magenta)
brushThickness = 10
eraserThickness = 50

# Canvas settings
imgCanvas = np.zeros((480, 640, 3), np.uint8)  # Black canvas
xp, yp = 0, 0  # Previous coordinates

# Drawing mode
drawingMode = False
fingers_up_prev = []
clear_counter = 0  # Counter for clear gesture detection
gesture_history = []  # Store recent gestures for smoothing
gesture_stable_count = 0  # Counter for stable gesture detection

# OLED display bounds (128x64 pixels)
oled_width = 128
oled_height = 64

def map_to_oled(x, y, img_width, img_height):
    """Map camera coordinates to OLED coordinates"""
    oled_x = int((x / img_width) * oled_width)
    oled_y = int((y / img_height) * oled_height)
    return min(max(oled_x, 0), oled_width-1), min(max(oled_y, 0), oled_height-1)

def get_stable_gesture(fingers):
    """Get stable gesture by smoothing recent detections"""
    global gesture_history, gesture_stable_count
    
    totalFingers = fingers.count(1)
    gesture_history.append(totalFingers)
    
    # Keep only last 5 frames
    if len(gesture_history) > 5:
        gesture_history.pop(0)
    
    # Get most common gesture from recent frames
    if len(gesture_history) >= 3:
        most_common = max(set(gesture_history), key=gesture_history.count)
        # Check if gesture is consistent
        if gesture_history.count(most_common) >= 3:
            return most_common
    
    return totalFingers
def send_drawing_data(x, y, drawing=True):
    """Send drawing coordinates to Arduino"""
    data = {
        "x": x,
        "y": y,
        "draw": drawing
    }
    try:
        # Uncomment when Arduino is connected
        # arduinoData.write((json.dumps(data) + "\n").encode())
        print(f"Sending: {data}")  # Debug print
    except:
        print("Arduino not connected")

while True:
    success, img = cap.read()
    img = cv2.flip(img, 1)  # Mirror the image
    h, w, c = img.shape
    
    # Find hands
    img = detector.findHands(img)
    lmList = detector.findPosition(img, draw=False)
    
    if len(lmList) != 0:
        # Get finger tip coordinates
        x1, y1 = lmList[8][1:]  # Index finger tip
        x2, y2 = lmList[12][1:]  # Middle finger tip
        
        # Check which fingers are up with improved detection
        fingers = []
        tipIds = [4, 8, 12, 16, 20]
        
        # Thumb - improved detection
        if lmList[tipIds[0]][1] > lmList[tipIds[0] - 1][1]:
            fingers.append(1)
        else:
            fingers.append(0)
            
        # Four fingers - improved detection with margin
        for id in range(1, 5):
            if lmList[tipIds[id]][2] < lmList[tipIds[id] - 2][2] - 10:  # Added margin
                fingers.append(1)
            else:
                fingers.append(0)
                
        # Get stable gesture
        stableFingers = get_stable_gesture(fingers)
        
        # Debug: Show finger count
        cv2.putText(img, f"Fingers: {stableFingers}", (10, 60), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2)
        
        # Drawing mode: Index finger up, middle finger down
        if stableFingers == 1 and fingers[1] == 1:  # Only index finger
            cv2.circle(img, (x1, y1), 15, drawColor, cv2.FILLED)
            
            if xp == 0 and yp == 0:
                xp, yp = x1, y1
                
            # Draw on canvas
            cv2.line(imgCanvas, (xp, yp), (x1, y1), drawColor, brushThickness)
            
            # Map to OLED coordinates and send to Arduino
            oled_x, oled_y = map_to_oled(x1, y1, w, h)
            send_drawing_data(oled_x, oled_y, True)
            
            drawingMode = True
            xp, yp = x1, y1
            
        # Eraser mode: Index and middle finger up
        elif stableFingers == 2 and fingers[1] == 1 and fingers[2] == 1:
            cv2.circle(img, (x1, y1), eraserThickness, (0, 0, 0), cv2.FILLED)
            cv2.circle(imgCanvas, (x1, y1), eraserThickness, (0, 0, 0), cv2.FILLED)
            
            # Send erase command to Arduino
            oled_x, oled_y = map_to_oled(x1, y1, w, h)
            send_drawing_data(oled_x, oled_y, False)
            
            drawingMode = False
            xp, yp = x1, y1
            
        # Clear canvas: All five fingers up (hold for stability)
        elif stableFingers == 5:
            clear_counter += 1
            if clear_counter > 10:  # Hold for ~10 frames to confirm
                imgCanvas = np.zeros((480, 640, 3), np.uint8)
                # Send clear command to Arduino
                send_drawing_data(-1, -1, False)  # Special clear command
                drawingMode = False
                xp, yp = 0, 0
                clear_counter = 0  # Reset counter
                cv2.putText(img, "SCREEN CLEARED!", (w//2-100, h//2), 
                            cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 3)
            else:
                cv2.putText(img, f"CLEARING... {clear_counter}/10", (w//2-100, h//2-50), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 0), 2)
            
        else:
            drawingMode = False
            xp, yp = 0, 0
            clear_counter = 0  # Reset clear counter when not all fingers up
            xp, yp = 0, 0
    
    # Blend the canvas with the camera image
    imgGray = cv2.cvtColor(imgCanvas, cv2.COLOR_BGR2GRAY)
    _, imgInv = cv2.threshold(imgGray, 50, 255, cv2.THRESH_BINARY_INV)
    imgInv = cv2.cvtColor(imgInv, cv2.COLOR_GRAY2BGR)
    img = cv2.bitwise_and(img, imgInv)
    img = cv2.bitwise_or(img, imgCanvas)
    
    # Add instructions
    cv2.putText(img, "Index: Draw | Index+Middle: Erase | All 5 (Hold): Clear", 
                (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
    
    # Show drawing mode status  
    if len(lmList) != 0:
        if stableFingers == 1:
            mode_text = "Drawing Mode"
            mode_color = (0, 255, 0)
        elif stableFingers == 2:
            mode_text = "Eraser Mode" 
            mode_color = (0, 0, 255)
        elif stableFingers == 5:
            mode_text = f"Clear Mode ({clear_counter}/10)"
            mode_color = (255, 255, 0)
        else:
            mode_text = "Ready"
            mode_color = (255, 255, 255)
    else:
        mode_text = "No Hand Detected"
        mode_color = (128, 128, 128)
        # Reset gesture history when no hand
        gesture_history = []
        clear_counter = 0
        
    cv2.putText(img, mode_text, (10, h-30), 
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, mode_color, 2)
    
    # Calculate FPS
    ctime = time.time()
    fps = 1 / (ctime - ptime)
    ptime = ctime
    cv2.putText(img, f"FPS: {int(fps)}", (w-100, 30), 
                cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)
    
    # Display
    cv2.imshow("Air Drawing", img)
    cv2.imshow("Canvas", imgCanvas)
    
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()