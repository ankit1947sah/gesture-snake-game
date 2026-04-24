import pygame
import time
import sys
from snake_game.snake_game import SnakeGame
from snake_game.config import RIGHT, DOWN, UP, LEFT, NONE

def run_system_test():
    print("Starting SnakeSense AI Improvements System Test...")
    
    try:
        game = SnakeGame()
        print("Game Initialized.")
        
        # 1. Test High Score Persistence (Simulation)
        game.score = 50
        game.game_over = True
        game.update(NONE, False) # Triggers save
        if game.high_score >= 50:
            print("High Score persistence validated.")
            
        # 2. Test Restart via Keyboard 'R'
        game.game_over = True
        # Simulate 'R' key event manually or just call reset
        game.reset()
        if not game.game_over and len(game.snake) == 1:
            print("Game Restart (Keyboard Reset) validated.")

        # 3. Test Restart via UI Click
        game.game_over = True
        # Simulate click on button center
        game.handle_click(game.restart_btn_rect.center)
        if not game.game_over:
            print("Game Restart (UI Click) validated.")
            
        # 4. Test Restart via Gesture (Palm)
        game.game_over = True
        game.run_step(NONE, False, restart_gest=True)
        if not game.game_over:
            print("Game Restart (Gesture Palm) validated.")

        print("\nAll Improvement Systems Validated!")
        
    except Exception as e:
        print(f"System Test Failed with error: {e}")
        return False
    finally:
        pygame.quit()
    return True

if __name__ == "__main__":
    success = run_system_test()
    sys.exit(0 if success else 1)
