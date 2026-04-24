import cv2
import mediapipe as mp
import threading
import time
import numpy as np
from collections import deque
from snake_game.config import *
from snake_game.utils import (
    calculate_distance, 
    draw_direction_arrow, 
    draw_status_text, 
    download_model,
    adjust_lighting,
    is_finger_up
)

# Import MediaPipe Tasks API
from mediapipe.tasks.python import vision
from mediapipe.tasks.python.vision import HandLandmarkerOptions, HandLandmarker, FaceDetectorOptions, FaceDetector
from mediapipe import Image, ImageFormat

class GestureController:
    def __init__(self):
        # State Management
        self.current_direction = NONE
        self.is_boosting = False
        self.is_restart_requested = False
        self.running = False
        self.hand_detected = False
        
        # Movement Tracking (Smoothing)
        self.tracking_history = deque(maxlen=SMOOTHING_BUFFER_SIZE)
        self.last_gesture_time = time.time()
        self.swipe_intensity = 0.0 # 0.0 to 1.0 for UI feedback
        
        # Latest Frame for Pygame Integration
        self.latest_frame = None
        self.frame_lock = threading.Lock()
        
        # Model Paths
        self.hand_model_path = HAND_LANDMARKER_PATH
        self.face_model_path = FACE_DETECTOR_PATH
        
        # Debug Stats
        self.fps = 0
        self.hand_confidence = 0.0

    def initialize_detectors(self):
        """Initializes MediaPipe Task detectors."""
        try:
            download_model(HAND_LANDMARKER_URL, self.hand_model_path)
            download_model(FACE_DETECTOR_URL, self.face_model_path)
            
            # Hand Landmarker Initialization
            hand_options = HandLandmarkerOptions(
                base_options=mp.tasks.BaseOptions(model_asset_path=self.hand_model_path),
                num_hands=1,
                min_hand_detection_confidence=DETECTION_CONFIDENCE,
                min_hand_presence_confidence=DETECTION_CONFIDENCE,
                min_tracking_confidence=TRACKING_CONFIDENCE
            )
            self.hand_landmarker = HandLandmarker.create_from_options(hand_options)

            # Face Detector Initialization
            face_options = FaceDetectorOptions(
                base_options=mp.tasks.BaseOptions(model_asset_path=self.face_model_path),
                min_detection_confidence=0.5
            )
            self.face_detector = FaceDetector.create_from_options(face_options)
            return True
        except Exception as e:
            print(f"Error initializing MediaPipe Task API: {e}")
            return False

    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self._run, daemon=True)
        self.thread.start()

    def stop(self):
        self.running = False
        if hasattr(self, 'thread'):
            self.thread.join()
        if hasattr(self, 'hand_landmarker') and self.hand_landmarker:
            self.hand_landmarker.close()
        if hasattr(self, 'face_detector') and self.face_detector:
            self.face_detector.close()

    def _is_up_gesture(self, landmarks):
        """Checks for specifically an 'UP' gesture (Index up, others down)."""
        index_up = is_finger_up(landmarks, 8)
        others_down = not any(is_finger_up(landmarks, f) for f in [12, 16, 20])
        return index_up and others_down

    def _process_gestures(self, hand_result):
        if not hand_result or not hand_result.hand_landmarks:
            self.hand_detected = False
            self.hand_confidence = 0.0
            self.swipe_intensity = 0.0
            return

        self.hand_detected = True
        landmarks = hand_result.hand_landmarks[0]
        self.hand_confidence = hand_result.hand_scores[0] if hasattr(hand_result, 'hand_scores') else 1.0
        
        # 1. Pinch Detection (Boost)
        dist = calculate_distance(landmarks[4], landmarks[8])
        self.is_boosting = dist < PINCH_THRESHOLD
        
        # 2. UP Gesture Detection (Restart)
        self.is_restart_requested = self._is_up_gesture(landmarks)

        # 3. Swipe Detection (Improved - Index-Tip Tracking + Cone Logic)
        # Landmark 8 = Index Tip
        target = landmarks[8]
        curr_pos = (target.x * FRAME_WIDTH, target.y * FRAME_HEIGHT)
        self.tracking_history.append(curr_pos)

        if len(self.tracking_history) == SMOOTHING_BUFFER_SIZE:
            first = self.tracking_history[0]
            last = self.tracking_history[-1]
            dx = last[0] - first[0]
            dy = last[1] - first[1]
            
            velocity = np.sqrt(dx**2 + dy**2)
            # Update intensity for UI feedback (normalized to VELOCITY_THRESHOLD)
            self.swipe_intensity = min(velocity / (VELOCITY_THRESHOLD * 2), 1.0)

            if time.time() - self.last_gesture_time > COOLDOWN_TIME:
                if velocity > VELOCITY_THRESHOLD:
                    # Swipe must be predominantly in one axis (Cone Logic)
                    # We check if the angle is within ~30 degrees of the axes
                    abs_dx = abs(dx)
                    abs_dy = abs(dy)
                    
                    if abs_dx > abs_dy * 1.7: # Mostly horizontal
                        self.current_direction = RIGHT if dx > 0 else LEFT
                        self.last_gesture_time = time.time()
                        self.tracking_history.clear()
                    elif abs_dy > abs_dx * 1.7: # Mostly vertical
                        self.current_direction = DOWN if dy > 0 else UP
                        self.last_gesture_time = time.time()
                        self.tracking_history.clear()

    def get_frame(self):
        """Returns the latest processed frame for Pygame blitting."""
        with self.frame_lock:
            return self.latest_frame

    def _run(self):
        if not self.initialize_detectors():
            return

        cap = cv2.VideoCapture(CAMERA_INDEX, cv2.CAP_DSHOW)
        cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
        cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)
        
        last_time = time.time()

        while self.running and cap.isOpened():
            success, frame = cap.read()
            if not success: break

            frame = cv2.flip(frame, 1)
            processed_frame = adjust_lighting(frame)
            
            rgb_frame = cv2.cvtColor(processed_frame, cv2.COLOR_BGR2RGB)
            mp_image = Image(image_format=ImageFormat.SRGB, data=rgb_frame)
            
            hand_result = self.hand_landmarker.detect(mp_image)
            face_result = self.face_detector.detect(mp_image)

            self._process_gestures(hand_result)
            
            canvas = frame.copy()
            # Draw Face Detection
            if face_result.detections:
                for det in face_result.detections:
                    bbox = det.bounding_box
                    cv2.rectangle(canvas, (int(bbox.origin_x), int(bbox.origin_y)), 
                                  (int(bbox.origin_x + bbox.width), int(bbox.origin_y + bbox.height)), 
                                  (255, 0, 0), 2)

            # Draw Hand Landmarks
            if hand_result.hand_landmarks:
                for hand_lms in hand_result.hand_landmarks:
                    for lm in hand_lms:
                        cv2.circle(canvas, (int(lm.x * FRAME_WIDTH), int(lm.y * FRAME_HEIGHT)), 3, (0, 255, 0), -1)

            # --- Visual Indicators for Intensity ---
            self.fps = 1.0 / (time.time() - last_time + 1e-6)
            last_time = time.time()
            
            # Status Overlays
            draw_status_text(canvas, f"FPS: {int(self.fps)}", (20, 30), size=0.6)
            if not self.hand_detected:
                draw_status_text(canvas, "NO HAND", (20, 70), color=COLOR_WARNING, size=0.8)
            else:
                color = (0, 255, 0) if self.swipe_intensity > 0.5 else (0, 200, 200)
                draw_status_text(canvas, f"STRENGTH", (20, 70), color=color, size=0.6)
                # Draw intensity bar
                bar_width = int(100 * self.swipe_intensity)
                cv2.rectangle(canvas, (20, 85), (20 + bar_width, 95), color, -1)
                cv2.rectangle(canvas, (20, 85), (120, 95), (255, 255, 255), 1)

            draw_direction_arrow(canvas, self.current_direction)
            
            # Branding
            cv2.putText(canvas, AUTHOR_BRANDING, (FRAME_WIDTH - 200, FRAME_HEIGHT - 20),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255, 255, 255), 1)

            with self.frame_lock:
                self.latest_frame = cv2.cvtColor(canvas, cv2.COLOR_BGR2RGB)

        cap.release()
