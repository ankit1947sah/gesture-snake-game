# --- Game Window Settings ---
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
GRID_SIZE = 20
GRID_WIDTH = WINDOW_WIDTH // GRID_SIZE
GRID_HEIGHT = WINDOW_HEIGHT // GRID_SIZE
AUTHOR_BRANDING = "Created by Ankit Kumar"

# --- Particle System Settings ---
PARTICLE_COUNT = 15
PARTICLE_LIFETIME = 1.0        # Seconds
PARTICLE_FADE_SPEED = 5        # Alpha reduction per frame
PARTICLE_COLORS = [(255, 255, 255), (15, 56, 15), (48, 98, 48)]

# --- Nokia Theme Colors ---
COLOR_BG = (155, 188, 15)      # Classic Nokia Green-Yellow
COLOR_SNAKE = (15, 56, 15)     # Darkest Green
COLOR_FOOD = (48, 98, 48)      # Dark Green
COLOR_TEXT = (15, 56, 15)
COLOR_UI_BG = (139, 172, 15)   # Slightly lighter green for UI elements

# --- Game Physics ---
BASE_SPEED = 10                # Frames per second
BOOST_SPEED = 20               # Speed when pinching
FPS_RENDER = 60                # Visual refresh rate

# --- Gesture Controller Settings ---
CAMERA_INDEX = 0
FRAME_WIDTH = 640
FRAME_HEIGHT = 480
GESTURE_THRESHOLD = 30         # Pixels movement to trigger swipe
VELOCITY_THRESHOLD = 10        # Lowered for easier swiping
PINCH_THRESHOLD = 0.04         # Normalized distance (improved)
SMOOTHING_BUFFER_SIZE = 8      # fewer frames = faster response
DETECTION_CONFIDENCE = 0.7
TRACKING_CONFIDENCE = 0.7
COOLDOWN_TIME = 0.35           # Slightly faster turns allowed

# --- High Score ---
HIGH_SCORE_FILE = "high_score.txt"

# --- Warning Color ---
COLOR_WARNING = (255, 50, 50)  # Red for missing hand

# --- MediaPipe Tasks Models ---
import os
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "models")
HAND_LANDMARKER_PATH = os.path.join(MODEL_DIR, "hand_landmarker.task")
FACE_DETECTOR_PATH = os.path.join(MODEL_DIR, "face_detector.tflite")

HAND_LANDMARKER_URL = "https://storage.googleapis.com/mediapipe-models/hand_landmarker/hand_landmarker/float16/latest/hand_landmarker.task"
FACE_DETECTOR_URL = "https://storage.googleapis.com/mediapipe-models/face_detector/blaze_face_short_range/float16/1/blaze_face_short_range.tflite"

# --- Directions ---
UP = (0, -1)
DOWN = (0, 1)
LEFT = (-1, 0)
RIGHT = (1, 0)
NONE = (0, 0)
