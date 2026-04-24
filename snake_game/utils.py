import numpy as np
import cv2
import math

def calculate_distance(p1, p2):
    """Calculates Euclidean distance between two points."""
    return math.sqrt((p1.x - p2.x)**2 + (p1.y - p2.y)**2)

def get_landmark_array(landmarks):
    """Converts MediaPipe landmarks to a numpy array of (x, y)."""
    return np.array([(lm.x, lm.y) for lm in landmarks])

def draw_direction_arrow(frame, direction, thickness=5):
    """Draws a visual direction arrow on the OpenCV frame."""
    h, w, _ = frame.shape
    center = (w // 2, h // 2)
    length = 50
    
    color = (0, 255, 0) # Green for CV visualization
    
    if direction == (0, -1): # UP
        end_point = (center[0], center[1] - length)
    elif direction == (0, 1): # DOWN
        end_point = (center[0], center[1] + length)
    elif direction == (-1, 0): # LEFT
        end_point = (center[0] - length, center[1])
    elif direction == (1, 0): # RIGHT
        end_point = (center[0] + length, center[1])
    else:
        return
        
    cv2.arrowedLine(frame, center, end_point, color, thickness)

import urllib.request
import os

def download_model(url, save_path):
    """Downloads a MediaPipe task model if it doesn't exist."""
    if os.path.exists(save_path):
        return
    
    print(f"Downloading model from {url}...")
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    try:
        urllib.request.urlretrieve(url, save_path)
        print(f"Successfully downloaded to {save_path}")
    except Exception as e:
        print(f"Failed to download model: {e}")
        raise

def adjust_lighting(frame):
    """Adjusts frame brightness and contrast for better detection."""
    # Convert to YUV to adjust luminance
    yuv = cv2.cvtColor(frame, cv2.COLOR_BGR2YUV)
    yuv[:, :, 0] = cv2.equalizeHist(yuv[:, :, 0])
    # Convert back to BGR
    res = cv2.cvtColor(yuv, cv2.COLOR_YUV2BGR)
    return res

def is_finger_up(hand_lms, finger_index):
    """Checks if a finger is extended based on y-coordinates."""
    tip = hand_lms[finger_index]
    pip = hand_lms[finger_index - 2]
    return tip.y < pip.y

def draw_status_text(frame, text, position=(20, 50), color=(0, 255, 0), size=1.0, shadow=True):
    """Draws improved status text with shadow for better readability."""
    if shadow:
        cv2.putText(frame, text, (position[0]+2, position[1]+2), 
                    cv2.FONT_HERSHEY_SIMPLEX, size, (0, 0, 0), 2, cv2.LINE_AA)
    cv2.putText(frame, text, position, cv2.FONT_HERSHEY_SIMPLEX, size, color, 2, cv2.LINE_AA)
