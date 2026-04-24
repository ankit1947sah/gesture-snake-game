import unittest
from snake_game.snake_game import SnakeGame
from snake_game.config import UP, DOWN, LEFT, RIGHT

class TestSnakeGameLogic(unittest.TestCase):
    def setUp(self):
        self.game = SnakeGame()

    def test_snake_movement(self):
        initial_head = self.game.snake[0]
        self.game.update(RIGHT, False)
        new_head = self.game.snake[0]
        self.assertEqual(new_head, (initial_head[0] + 1, initial_head[1]))

    def test_snake_growth(self):
        initial_length = len(self.game.snake)
        # Force food position
        self.game.food = (self.game.snake[0][0] + 1, self.game.snake[0][1])
        self.game.update(RIGHT, False)
        self.assertEqual(len(self.game.snake), initial_length + 1)
        self.assertEqual(self.game.score, 10)

    def test_wall_collision(self):
        # Move snake to the far right until it hits the wall
        for _ in range(100):
            self.game.update(RIGHT, False)
            if self.game.game_over:
                break
        self.assertTrue(self.game.game_over)

    def test_self_collision(self):
        # Grow snake a bit
        self.game.snake = [(10, 10), (9, 10), (8, 10), (7, 10), (6, 10)]
        # Head is at (10, 10). Move UP, then LEFT, then DOWN
        self.game.update(UP, False)    # Head: (10, 9)
        self.game.update(LEFT, False)  # Head: (9, 9)
        self.game.update(DOWN, False)  # Head: (9, 10) - CRASH
        self.assertTrue(self.game.game_over)

if __name__ == "__main__":
    unittest.main()
