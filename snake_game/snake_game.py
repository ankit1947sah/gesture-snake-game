import pygame
import random
import time
import os
import math
from snake_game.config import *

class Particle:
    def __init__(self, x, y, color):
        self.x = x
        self.y = y
        self.color = color
        self.vx = random.uniform(-3, 3)
        self.vy = random.uniform(-3, 3)
        self.life = 255
        self.alpha_speed = random.randint(5, 10)

    def update(self):
        self.x += self.vx
        self.y += self.vy
        self.life -= self.alpha_speed
        return self.life > 0

    def draw(self, surface):
        if self.life > 0:
            s = pygame.Surface((4, 4))
            s.set_alpha(self.life)
            s.fill(self.color)
            surface.blit(s, (self.x, self.y))

class SnakeGame:
    def __init__(self):
        pygame.init()
        self.game_area_width = WINDOW_WIDTH
        self.sidebar_width = 300
        self.sidebar_height = 225
        self.screen = pygame.display.set_mode((self.game_area_width + self.sidebar_width + 60, WINDOW_HEIGHT))
        pygame.display.set_caption(f"SnakeSense AI - {AUTHOR_BRANDING}")
        self.clock = pygame.time.Clock()
        
        self.font = pygame.font.SysFont("Courier New", 24, bold=True)
        self.large_font = pygame.font.SysFont("Courier New", 64, bold=True)
        self.medium_font = pygame.font.SysFont("Courier New", 32, bold=True)
        self.small_font = pygame.font.SysFont("Courier New", 18, bold=True)
        
        self.high_score = self._load_high_score()
        self.particles = []
        self.restart_btn_rect = pygame.Rect(self.game_area_width // 2 - 100, WINDOW_HEIGHT // 2 + 80, 200, 50)
        
        # Feedback State
        self.last_dir_change_time = 0
        self.last_gest_dir = NONE
        
        self.reset()

    def _load_high_score(self):
        if os.path.exists(HIGH_SCORE_FILE):
            try:
                with open(HIGH_SCORE_FILE, "r") as f:
                    return int(f.read().strip())
            except: return 0
        return 0

    def _save_high_score(self):
        with open(HIGH_SCORE_FILE, "w") as f:
            f.write(str(self.high_score))

    def reset(self):
        self.snake = [(GRID_WIDTH // 2, GRID_HEIGHT // 2)]
        self.direction = RIGHT
        self.next_direction = RIGHT
        self.food = self._spawn_food()
        self.score = 0
        self.game_over = False
        self.start_time = time.time()
        self.particles = []

    def _spawn_food(self):
        while True:
            food = (random.randint(0, GRID_WIDTH - 1), random.randint(0, GRID_HEIGHT - 1))
            if food not in self.snake: return food

    def _spawn_particles(self, x, y, color):
        for _ in range(PARTICLE_COUNT):
            self.particles.append(Particle(x * GRID_SIZE + GRID_SIZE//2, y * GRID_SIZE + GRID_SIZE//2, color))

    def update(self, gest_dir, is_boosting):
        self.particles = [p for p in self.particles if p.update()]
        if self.game_over: return

        if gest_dir != NONE and gest_dir != self.last_gest_dir:
            if (gest_dir[0] * -1, gest_dir[1] * -1) != self.direction:
                self.next_direction = gest_dir
                self.last_dir_change_time = time.time() # For pulse effect
            self.last_gest_dir = gest_dir

        self.direction = self.next_direction
        head_x, head_y = self.snake[0]
        dx, dy = self.direction
        new_head = (head_x + dx, head_y + dy)

        if (new_head[0] < 0 or new_head[0] >= GRID_WIDTH or
            new_head[1] < 0 or new_head[1] >= GRID_HEIGHT or
            new_head in self.snake):
            self._spawn_particles(head_x, head_y, (255, 50, 50))
            self.game_over = True
            if self.score > self.high_score:
                self.high_score = self.score
                self._save_high_score()
            return

        self.snake.insert(0, new_head)
        if new_head == self.food:
            self.score += 10
            self._spawn_particles(self.food[0], self.food[1], (250, 250, 250))
            self.food = self._spawn_food()
        else:
            self.snake.pop()

    def draw(self, camera_frame=None, swipe_intensity=0.0):
        self.screen.fill(COLOR_BG)
        sidebar_x = self.game_area_width + 30

        # 1. Game Area
        game_surf = pygame.Surface((self.game_area_width, WINDOW_HEIGHT))
        game_surf.fill(COLOR_BG)
        for x in range(0, self.game_area_width, GRID_SIZE):
            pygame.draw.line(game_surf, COLOR_UI_BG, (x, 0), (x, WINDOW_HEIGHT), 1)
        for y in range(0, WINDOW_HEIGHT, GRID_SIZE):
            pygame.draw.line(game_surf, COLOR_UI_BG, (0, y), (self.game_area_width, y), 1)
        for p in self.particles: p.draw(game_surf)
        if int(time.time() * 5) % 2:
            pygame.draw.rect(game_surf, COLOR_FOOD, (self.food[0] * GRID_SIZE + 2, self.food[1] * GRID_SIZE + 2, GRID_SIZE - 4, GRID_SIZE - 4))
        for i, segment in enumerate(self.snake):
            color = COLOR_SNAKE if i == 0 else COLOR_FOOD
            pygame.draw.rect(game_surf, color, (segment[0] * GRID_SIZE + 1, segment[1] * GRID_SIZE + 1, GRID_SIZE - 2, GRID_SIZE - 2))
        
        # Direction Pulse
        if time.time() - self.last_dir_change_time < 0.3:
            pulse_color = (255, 255, 255, 100)
            pygame.draw.rect(game_surf, pulse_color, (0, 0, self.game_area_width, WINDOW_HEIGHT), 5)

        self.screen.blit(game_surf, (0, 0))

        # 2. Sidebar
        sidebar_x = self.game_area_width + 30
        
        # Score Section
        score_label = self.medium_font.render(f"SCORE: {self.score}", True, COLOR_TEXT)
        self.screen.blit(score_label, (sidebar_x, 15))
        best_label = self.small_font.render(f"BEST: {self.high_score}", True, COLOR_TEXT)
        self.screen.blit(best_label, (sidebar_x, 50))

        # Camera Section (Moved up)
        cam_y = 85
        pygame.draw.rect(self.screen, COLOR_TEXT, (sidebar_x - 4, cam_y - 4, self.sidebar_width + 8, self.sidebar_height + 8), 2)
        if camera_frame is not None:
            frame_surf = pygame.pixelcopy.make_surface(camera_frame.swapaxes(0, 1))
            frame_surf = pygame.transform.scale(frame_surf, (self.sidebar_width, self.sidebar_height))
            self.screen.blit(frame_surf, (sidebar_x, cam_y))
        else:
            pygame.draw.rect(self.screen, COLOR_UI_BG, (sidebar_x, cam_y, self.sidebar_width, self.sidebar_height))
            loading = self.small_font.render("LOADING CAMERA...", True, COLOR_BG)
            self.screen.blit(loading, loading.get_rect(center=(sidebar_x + self.sidebar_width//2, cam_y + self.sidebar_height//2)))

        # Gesture Accuracy Feed (Swipe Intensity Bar)
        bar_y = cam_y + self.sidebar_height + 25
        self.screen.blit(self.small_font.render("SWIPE STRENGTH:", True, COLOR_TEXT), (sidebar_x, bar_y))
        pygame.draw.rect(self.screen, COLOR_UI_BG, (sidebar_x, bar_y + 25, self.sidebar_width, 15))
        intensity_w = int(self.sidebar_width * swipe_intensity)
        intensity_color = (255, 255, 255) if swipe_intensity > 0.8 else (48, 98, 48)
        pygame.draw.rect(self.screen, intensity_color, (sidebar_x, bar_y + 25, intensity_w, 15))

        # Instructions Section
        instr_y = bar_y + 55
        pygame.draw.line(self.screen, COLOR_UI_BG, (sidebar_x, instr_y), (sidebar_x + self.sidebar_width, instr_y), 2)
        
        tips = [
            "HOW TO MOVE:",
            "• Flick Index FAST",
            "  (U/D/L/R)",
            "",
            "HOW TO RESTART:",
            "• INDEX UP gesture",
            "• Or press 'R' key"
        ]
        
        for i, tip in enumerate(tips):
            color = COLOR_TEXT if "HOW TO" in tip else COLOR_FOOD
            tip_surf = self.small_font.render(tip, True, color)
            self.screen.blit(tip_surf, (sidebar_x, instr_y + 12 + i * 20))

        # Branding (Moved to very bottom, using small font)
        brand_txt = self.small_font.render(AUTHOR_BRANDING, True, COLOR_TEXT)
        self.screen.blit(brand_txt, (sidebar_x, WINDOW_HEIGHT - 30))

        if self.game_over:
            self._draw_game_over()

        pygame.display.flip()

    def _draw_game_over(self):
        overlay = pygame.Surface((self.game_area_width, WINDOW_HEIGHT), pygame.SRCALPHA)
        overlay.fill((155, 188, 15, 220))
        self.screen.blit(overlay, (0, 0))

        title = self.large_font.render("GAME OVER", True, COLOR_TEXT)
        self.screen.blit(title, title.get_rect(center=(self.game_area_width//2, WINDOW_HEIGHT//2 - 100)))

        score_msg = self.medium_font.render(f"FINAL SCORE: {self.score}", True, COLOR_TEXT)
        self.screen.blit(score_msg, score_msg.get_rect(center=(self.game_area_width//2, WINDOW_HEIGHT//2 - 20)))

        pygame.draw.rect(self.screen, COLOR_SNAKE, self.restart_btn_rect, border_radius=10)
        btn_txt = self.font.render("RESTART (R)", True, COLOR_BG)
        self.screen.blit(btn_txt, btn_txt.get_rect(center=self.restart_btn_rect.center))

        if int(time.time() * 2) % 2 == 0:
            hint = self.font.render("or show INDEX UP gesture", True, COLOR_FOOD)
            self.screen.blit(hint, hint.get_rect(center=(self.game_area_width//2, WINDOW_HEIGHT//2 + 160)))

    def handle_click(self, pos):
        if self.game_over and self.restart_btn_rect.collidepoint(pos):
            self.reset()

    def run_step(self, gest_dir, is_boosting, restart_gest=False, camera_frame=None, swipe_intensity=0.0):
        if self.game_over and restart_gest:
            self.reset()
            return

        self.update(gest_dir, is_boosting)
        self.draw(camera_frame, swipe_intensity)
        
        speed = BOOST_SPEED if is_boosting else BASE_SPEED
        self.clock.tick(speed)
