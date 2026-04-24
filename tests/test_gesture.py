import unittest
from unittest.mock import MagicMock
from snake_game.gesture_controller import GestureController
from snake_game.config import UP, DOWN, LEFT, RIGHT, NONE, FRAME_WIDTH, FRAME_HEIGHT

class TestGestureLogic(unittest.TestCase):
    def setUp(self):
        self.controller = GestureController()
        # Bypass cooldown for testing
        self.controller.last_gesture_time = 0

    def create_mock_landmark(self, x, y):
        lm = MagicMock()
        lm.x = x
        lm.y = y
        return lm

    def test_up_gesture_detection_for_restart(self):
        # Index UP, others DOWN
        mock_result = MagicMock()
        lms = [self.create_mock_landmark(0.5, 0.5)] * 21
        
        # Index: Tip(8) Up, PIP(6) Down
        lms[8] = self.create_mock_landmark(0.5, 0.1)
        lms[6] = self.create_mock_landmark(0.5, 0.3)
        
        # Middle: Tip(12) Down, PIP(10) Up (relative to tip)
        lms[12] = self.create_mock_landmark(0.5, 0.5)
        lms[10] = self.create_mock_landmark(0.5, 0.4)
        
        # Ring/Pinky also down
        lms[16] = self.create_mock_landmark(0.5, 0.5)
        lms[14] = self.create_mock_landmark(0.5, 0.4)
        lms[20] = self.create_mock_landmark(0.5, 0.5)
        lms[18] = self.create_mock_landmark(0.5, 0.4)
        
        mock_result.hand_landmarks = [lms]
        self.controller._process_gestures(mock_result)
        self.assertTrue(self.controller.is_restart_requested)

    def test_swipe_directions(self):
        # Test basic swipes
        mock_result = MagicMock()
        lms = [self.create_mock_landmark(0.5, 0.5)] * 21
        
        # Fill buffer (SMOOTHING_BUFFER_SIZE = 10)
        for _ in range(10):
            lms[0] = self.create_mock_landmark(0.5, 0.5)
            mock_result.hand_landmarks = [lms]
            self.controller._process_gestures(mock_result)

        # Flick Right (Velocity > 12)
        lms[8] = self.create_mock_landmark(0.7, 0.5) # x: 320 -> 448 (Diff 128)
        mock_result.hand_landmarks = [lms]
        self.controller._process_gestures(mock_result)
        
        self.assertEqual(self.controller.current_direction, RIGHT)

if __name__ == "__main__":
    unittest.main()
