import pygame
import sys
import traceback
from snake_game.snake_game import SnakeGame
from snake_game.gesture_controller import GestureController
from snake_game.config import NONE

def main():
    print("Starting SnakeSense AI - Tuba Khan Edition...")
    
    try:
        game = SnakeGame()
    except Exception as e:
        print(f"Error initializing Pygame: {e}")
        traceback.print_exc()
        return

    controller = GestureController()
    
    try:
        controller.start()
        print("Gesture Controller initialized and running.")
        
        running = True
        while running:
            # Event Handling
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    elif event.key == pygame.K_r:
                        if game.game_over:
                            game.reset()
                elif event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1: # Left click
                        game.handle_click(event.pos)

            # Get inputs from controller
            gest_dir = controller.current_direction
            is_boosting = controller.is_boosting
            restart_gest = controller.is_restart_requested
            camera_frame = controller.get_frame()
            swipe_intensity = controller.swipe_intensity

            # Step Game Logic
            game.run_step(gest_dir, is_boosting, restart_gest, camera_frame, swipe_intensity)

    except Exception as e:
        print(f"An unexpected error occurred during execution: {e}")
        traceback.print_exc()
    finally:
        print("Shutting down SnakeSense AI...")
        controller.stop()
        pygame.quit()
        sys.exit()

if __name__ == "__main__":
    main()
