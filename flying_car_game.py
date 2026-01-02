"""
Flying Car Game - A Flappy Bird style game with a sports car
Enhanced version with music, difficulty settings, and gap-based scoring
"""
import pygame
import random
import sys
import os
import math

# Initialize Pygame
pygame.init()
pygame.mixer.init()

# Constants
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
SKY_BLUE = (135, 206, 235)
RED = (220, 20, 60)
YELLOW = (255, 215, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (64, 64, 64)
GREEN = (50, 205, 50)
ORANGE = (255, 165, 0)
BLUE = (70, 130, 180)

# Game variables
GRAVITY = 0.5
PIPE_WIDTH = 70
PIPE_VELOCITY = 3
SPAWN_PIPE_EVENT = pygame.USEREVENT
PIPE_SPAWN_TIME = 1500  # milliseconds

# Difficulty settings (jump strength)
DIFFICULTY_SETTINGS = {
    'Easy': {'jump': -12, 'name': 'Easy', 'color': GREEN},
    'Normal': {'jump': -10, 'name': 'Normal', 'color': BLUE},
    'Hard': {'jump': -8, 'name': 'Hard', 'color': RED}
}

# Gap settings (width and points)
GAP_SETTINGS = {
    'Wide': {'size': 250, 'points': 1, 'weight': 0.5, 'color': GREEN},
    'Normal': {'size': 200, 'points': 2, 'weight': 0.35, 'color': ORANGE},
    'Narrow': {'size': 150, 'points': 3, 'weight': 0.15, 'color': RED}
}


class SoundManager:
    """Manage game sounds and music"""

    def __init__(self):
        self.music_enabled = True
        self.sfx_enabled = True
        self.music_loaded = False

        # Try to load background music
        self.load_music()

        # Generate sound effects
        self.generate_sounds()

    def load_music(self):
        """Load background music if available"""
        music_dir = "music"
        music_files = []

        if os.path.exists(music_dir):
            for file in os.listdir(music_dir):
                if file.endswith(('.mp3', '.ogg', '.wav')):
                    music_files.append(os.path.join(music_dir, file))

        if music_files:
            try:
                pygame.mixer.music.load(music_files[0])
                pygame.mixer.music.set_volume(0.3)
                self.music_loaded = True
            except:
                self.music_loaded = False

    def generate_sounds(self):
        """Generate simple sound effects using sine waves"""
        self.jump_sound = None
        self.score_sound = None
        self.game_over_sound = None

        try:
            import numpy as np
            # Jump sound - rising tone
            self.jump_sound = self.create_beep(440, 0.1, np)

            # Score sound - pleasant chime
            self.score_sound = self.create_beep(880, 0.15, np)

            # Game over sound - descending tone
            self.game_over_sound = self.create_beep(220, 0.3, np)
        except Exception as e:
            print(f"Sound generation disabled (numpy may not be installed): {e}")
            pass

    def create_beep(self, frequency, duration, np):
        """Create a simple beep sound using numpy"""
        sample_rate = 22050
        n_samples = int(round(duration * sample_rate))

        # Generate sine wave using numpy
        t = np.linspace(0, duration, n_samples)
        wave = np.sin(2.0 * np.pi * frequency * t)

        # Convert to 16-bit audio
        wave = (wave * 32767 * 0.3).astype(np.int16)

        # Create stereo sound
        stereo_wave = np.column_stack((wave, wave))

        sound = pygame.sndarray.make_sound(stereo_wave)
        return sound

    def play_music(self):
        """Start playing background music"""
        if self.music_enabled and self.music_loaded:
            try:
                pygame.mixer.music.play(-1)  # Loop indefinitely
            except:
                pass

    def stop_music(self):
        """Stop background music"""
        try:
            pygame.mixer.music.stop()
        except:
            pass

    def play_jump(self):
        """Play jump sound effect"""
        if self.sfx_enabled and self.jump_sound:
            try:
                self.jump_sound.play()
            except:
                pass

    def play_score(self):
        """Play score sound effect"""
        if self.sfx_enabled and self.score_sound:
            try:
                self.score_sound.play()
            except:
                pass

    def play_game_over(self):
        """Play game over sound effect"""
        if self.sfx_enabled and self.game_over_sound:
            try:
                self.game_over_sound.play()
            except:
                pass


class Car:
    """Sports car player class"""

    def __init__(self, x, y, jump_strength):
        self.x = x
        self.y = y
        self.velocity = 0
        self.width = 60
        self.height = 30
        self.angle = 0
        self.jump_strength = jump_strength

    def jump(self):
        """Make the car jump"""
        self.velocity = self.jump_strength

    def update(self):
        """Update car position and physics"""
        self.velocity += GRAVITY
        self.y += self.velocity

        # Update angle based on velocity (tilt effect)
        self.angle = max(-20, min(20, -self.velocity * 2))

        # Keep car on screen
        if self.y < 0:
            self.y = 0
            self.velocity = 0
        elif self.y > SCREEN_HEIGHT - self.height:
            self.y = SCREEN_HEIGHT - self.height
            self.velocity = 0

    def draw(self, screen):
        """Draw the sports car"""
        # Create a surface for the car
        car_surface = pygame.Surface((self.width, self.height), pygame.SRCALPHA)

        # Car body (main rectangle)
        pygame.draw.rect(car_surface, RED, (10, 10, 50, 15), border_radius=3)

        # Car roof/windshield
        pygame.draw.polygon(car_surface, DARK_GRAY, [(20, 10), (30, 5), (40, 5), (45, 10)])

        # Wheels
        pygame.draw.circle(car_surface, BLACK, (20, 25), 5)
        pygame.draw.circle(car_surface, BLACK, (45, 25), 5)

        # Headlights
        pygame.draw.circle(car_surface, YELLOW, (57, 15), 3)

        # Spoiler
        pygame.draw.rect(car_surface, BLACK, (8, 8, 5, 8))

        # Rotate the car based on angle
        rotated_car = pygame.transform.rotate(car_surface, self.angle)
        rect = rotated_car.get_rect(center=(self.x + self.width // 2, self.y + self.height // 2))

        screen.blit(rotated_car, rect.topleft)

    def get_rect(self):
        """Get collision rectangle"""
        return pygame.Rect(self.x, self.y, self.width, self.height)


class Pipe:
    """Obstacle pipe/building class with variable gap sizes"""

    def __init__(self, x):
        self.x = x
        self.width = PIPE_WIDTH
        self.passed = False

        # Randomly select gap type based on weights
        gap_types = list(GAP_SETTINGS.keys())
        weights = [GAP_SETTINGS[gt]['weight'] for gt in gap_types]
        self.gap_type = random.choices(gap_types, weights=weights)[0]

        self.gap_size = GAP_SETTINGS[self.gap_type]['size']
        self.points = GAP_SETTINGS[self.gap_type]['points']
        self.color = GAP_SETTINGS[self.gap_type]['color']

        # Calculate gap position
        self.gap_y = random.randint(150, SCREEN_HEIGHT - self.gap_size - 150)

    def update(self):
        """Move pipe to the left"""
        self.x -= PIPE_VELOCITY

    def draw(self, screen):
        """Draw the obstacle pipes (buildings)"""
        # Top building
        top_height = self.gap_y
        pygame.draw.rect(screen, GRAY, (self.x, 0, self.width, top_height))
        pygame.draw.rect(screen, DARK_GRAY, (self.x, 0, self.width, top_height), 3)

        # Add windows to top building
        for i in range(0, top_height - 20, 30):
            for j in range(10, self.width - 10, 20):
                pygame.draw.rect(screen, YELLOW, (self.x + j, i + 10, 8, 12))

        # Bottom building
        bottom_y = self.gap_y + self.gap_size
        bottom_height = SCREEN_HEIGHT - bottom_y
        pygame.draw.rect(screen, GRAY, (self.x, bottom_y, self.width, bottom_height))
        pygame.draw.rect(screen, DARK_GRAY, (self.x, bottom_y, self.width, bottom_height), 3)

        # Add windows to bottom building
        for i in range(bottom_y + 10, SCREEN_HEIGHT - 20, 30):
            for j in range(10, self.width - 10, 20):
                pygame.draw.rect(screen, YELLOW, (self.x + j, i, 8, 12))

        # Draw gap indicator (colored line on the side)
        gap_center = self.gap_y + self.gap_size // 2
        pygame.draw.circle(screen, self.color, (self.x + self.width // 2, gap_center), 8)

        # Draw points value in the gap
        font = pygame.font.Font(None, 24)
        points_text = font.render(f"+{self.points}", True, WHITE)
        points_rect = points_text.get_rect(center=(self.x + self.width // 2, gap_center))
        screen.blit(points_text, points_rect)

    def is_off_screen(self):
        """Check if pipe is off screen"""
        return self.x + self.width < 0

    def collides_with(self, car):
        """Check collision with car"""
        car_rect = car.get_rect()

        # Top pipe collision
        top_pipe = pygame.Rect(self.x, 0, self.width, self.gap_y)
        if car_rect.colliderect(top_pipe):
            return True

        # Bottom pipe collision
        bottom_pipe = pygame.Rect(self.x, self.gap_y + self.gap_size, self.width,
                                   SCREEN_HEIGHT - (self.gap_y + self.gap_size))
        if car_rect.colliderect(bottom_pipe):
            return True

        return False


class Game:
    """Main game class"""

    def __init__(self):
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Flying Car Game - Enhanced Edition")
        self.clock = pygame.time.Clock()
        self.font = pygame.font.Font(None, 48)
        self.small_font = pygame.font.Font(None, 32)
        self.tiny_font = pygame.font.Font(None, 24)

        # Sound manager (with error handling)
        try:
            self.sound_manager = SoundManager()
            print("✓ Sound system initialized")
        except Exception as e:
            print(f"Warning: Sound system disabled - {e}")
            self.sound_manager = None

        # Game state
        self.difficulty = None
        self.in_menu = True
        self.high_score = 0

        self.reset_game()

    def reset_game(self):
        """Reset game state"""
        if self.difficulty:
            jump_strength = DIFFICULTY_SETTINGS[self.difficulty]['jump']
            self.car = Car(100, SCREEN_HEIGHT // 2, jump_strength)
        else:
            self.car = Car(100, SCREEN_HEIGHT // 2, -10)

        self.pipes = []
        self.score = 0
        self.game_over = False
        self.game_started = False

    def handle_menu_events(self, event):
        """Handle menu events for difficulty selection"""
        if event.type == pygame.KEYDOWN:
            # SPACE selects Normal difficulty by default
            if event.key == pygame.K_SPACE:
                print("SPACE in menu - selecting Normal difficulty")
                self.difficulty = 'Normal'
                self.in_menu = False
                self.reset_game()
                print(f"Game ready - in_menu: {self.in_menu}, difficulty: {self.difficulty}")
                if self.sound_manager:
                    self.sound_manager.play_music()
            elif event.key == pygame.K_1:
                print("Easy difficulty selected")
                self.difficulty = 'Easy'
                self.in_menu = False
                self.reset_game()
                print(f"Game ready - in_menu: {self.in_menu}, difficulty: {self.difficulty}")
                if self.sound_manager:
                    self.sound_manager.play_music()
            elif event.key == pygame.K_2:
                print("Normal difficulty selected")
                self.difficulty = 'Normal'
                self.in_menu = False
                self.reset_game()
                print(f"Game ready - in_menu: {self.in_menu}, difficulty: {self.difficulty}")
                if self.sound_manager:
                    self.sound_manager.play_music()
            elif event.key == pygame.K_3:
                print("Hard difficulty selected")
                self.difficulty = 'Hard'
                self.in_menu = False
                self.reset_game()
                print(f"Game ready - in_menu: {self.in_menu}, difficulty: {self.difficulty}")
                if self.sound_manager:
                    self.sound_manager.play_music()
            elif event.key == pygame.K_m:
                if self.sound_manager:
                    self.sound_manager.music_enabled = not self.sound_manager.music_enabled
                    if self.sound_manager.music_enabled:
                        self.sound_manager.play_music()
                    else:
                        self.sound_manager.stop_music()
            elif event.key == pygame.K_s:
                if self.sound_manager:
                    self.sound_manager.sfx_enabled = not self.sound_manager.sfx_enabled

    def handle_events(self):
        """Handle game events"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if self.in_menu:
                self.handle_menu_events(event)
                continue

            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    print(f"SPACE pressed - game_started: {self.game_started}, game_over: {self.game_over}")

                    if self.game_over:
                        print("Returning to menu from game over")
                        self.in_menu = True
                        self.difficulty = None
                    elif not self.game_started:
                        print("Starting game!")
                        self.game_started = True
                        pygame.time.set_timer(SPAWN_PIPE_EVENT, PIPE_SPAWN_TIME)
                        self.car.jump()
                        if self.sound_manager:
                            self.sound_manager.play_jump()
                    else:
                        print("Car jump")
                        self.car.jump()
                        if self.sound_manager:
                            self.sound_manager.play_jump()

                elif event.key == pygame.K_ESCAPE:
                    self.in_menu = True
                    self.difficulty = None
                    self.game_started = False
                    pygame.time.set_timer(SPAWN_PIPE_EVENT, 0)

            if event.type == SPAWN_PIPE_EVENT and self.game_started and not self.game_over:
                self.pipes.append(Pipe(SCREEN_WIDTH))

        return True

    def update(self):
        """Update game state"""
        if self.in_menu:
            return

        if not self.game_started:
            return

        if self.game_over:
            return

        # Update car
        self.car.update()

        # Update pipes
        for pipe in self.pipes[:]:
            pipe.update()

            # Check for scoring
            if not pipe.passed and pipe.x + pipe.width < self.car.x:
                pipe.passed = True
                self.score += pipe.points
                if self.sound_manager:
                    self.sound_manager.play_score()

            # Remove off-screen pipes
            if pipe.is_off_screen():
                self.pipes.remove(pipe)

            # Check collision
            if pipe.collides_with(self.car):
                self.game_over = True
                pygame.time.set_timer(SPAWN_PIPE_EVENT, 0)
                if self.sound_manager:
                    self.sound_manager.play_game_over()
                if self.score > self.high_score:
                    self.high_score = self.score

        # Check ground/ceiling collision
        if self.car.y <= 0 or self.car.y >= SCREEN_HEIGHT - self.car.height:
            self.game_over = True
            pygame.time.set_timer(SPAWN_PIPE_EVENT, 0)
            if self.sound_manager:
                self.sound_manager.play_game_over()
            if self.score > self.high_score:
                self.high_score = self.score

    def draw_menu(self):
        """Draw difficulty selection menu"""
        self.screen.fill(SKY_BLUE)

        # Title
        title = self.font.render("FLYING CAR GAME", True, BLACK)
        title_rect = title.get_rect(center=(SCREEN_WIDTH // 2, 100))
        self.screen.blit(title, title_rect)

        # Subtitle
        subtitle = self.small_font.render("Select Difficulty (Jump Control)", True, DARK_GRAY)
        subtitle_rect = subtitle.get_rect(center=(SCREEN_WIDTH // 2, 160))
        self.screen.blit(subtitle, subtitle_rect)

        # Quick start hint
        quick_hint = self.tiny_font.render("Press SPACE for Normal or 1/2/3 to choose", True, BLACK)
        quick_rect = quick_hint.get_rect(center=(SCREEN_WIDTH // 2, 195))
        self.screen.blit(quick_hint, quick_rect)

        # Difficulty options
        y_offset = 230
        for i, (key, settings) in enumerate(DIFFICULTY_SETTINGS.items(), 1):
            color = settings['color']
            text = self.small_font.render(f"{i}. {settings['name']} - Jump: {abs(settings['jump'])}", True, color)
            text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, y_offset + i * 50))

            # Draw button background
            button_rect = pygame.Rect(text_rect.x - 20, text_rect.y - 10,
                                     text_rect.width + 40, text_rect.height + 20)
            pygame.draw.rect(self.screen, color, button_rect, 3, border_radius=10)

            self.screen.blit(text, text_rect)

        # Gap scoring info
        info_y = 430
        info_text = self.tiny_font.render("Gap Difficulty & Points:", True, BLACK)
        info_rect = info_text.get_rect(center=(SCREEN_WIDTH // 2, info_y))
        self.screen.blit(info_text, info_rect)

        gap_info = f"Wide (+1) | Normal (+2) | Narrow (+3)"
        gap_text = self.tiny_font.render(gap_info, True, DARK_GRAY)
        gap_rect = gap_text.get_rect(center=(SCREEN_WIDTH // 2, info_y + 30))
        self.screen.blit(gap_text, gap_rect)

        # Audio controls
        audio_y = 510
        if self.sound_manager:
            music_status = "ON" if self.sound_manager.music_enabled else "OFF"
            sfx_status = "ON" if self.sound_manager.sfx_enabled else "OFF"
            audio_text = self.tiny_font.render(f"Press M: Music [{music_status}] | S: SFX [{sfx_status}]",
                                              True, DARK_GRAY)
        else:
            audio_text = self.tiny_font.render("Audio: Disabled (install numpy for sound)",
                                              True, DARK_GRAY)
        audio_rect = audio_text.get_rect(center=(SCREEN_WIDTH // 2, audio_y))
        self.screen.blit(audio_text, audio_rect)

        # High score
        if self.high_score > 0:
            hs_text = self.small_font.render(f"High Score: {self.high_score}", True, YELLOW)
            hs_rect = hs_text.get_rect(center=(SCREEN_WIDTH // 2, 560))

            # Draw shadow
            shadow = self.small_font.render(f"High Score: {self.high_score}", True, BLACK)
            shadow_rect = shadow.get_rect(center=(SCREEN_WIDTH // 2 + 2, 562))
            self.screen.blit(shadow, shadow_rect)
            self.screen.blit(hs_text, hs_rect)

    def draw(self):
        """Draw everything"""
        if self.in_menu:
            self.draw_menu()
            pygame.display.flip()
            return

        # Background
        self.screen.fill(SKY_BLUE)

        # Draw clouds
        for i in range(3):
            x = (i * 300 + pygame.time.get_ticks() // 50) % (SCREEN_WIDTH + 100)
            pygame.draw.ellipse(self.screen, WHITE, (x, 50 + i * 80, 80, 40))
            pygame.draw.ellipse(self.screen, WHITE, (x + 30, 40 + i * 80, 80, 40))
            pygame.draw.ellipse(self.screen, WHITE, (x + 60, 50 + i * 80, 80, 40))

        # Draw pipes
        for pipe in self.pipes:
            pipe.draw(self.screen)

        # Draw car
        self.car.draw(self.screen)

        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, BLACK)
        self.screen.blit(score_text, (10, 10))

        # Draw difficulty indicator
        if self.difficulty:
            diff_color = DIFFICULTY_SETTINGS[self.difficulty]['color']
            diff_text = self.tiny_font.render(f"Difficulty: {self.difficulty}", True, diff_color)
            self.screen.blit(diff_text, (10, 60))

        # Draw high score
        if self.high_score > 0:
            hs_text = self.tiny_font.render(f"High: {self.high_score}", True, YELLOW)
            self.screen.blit(hs_text, (SCREEN_WIDTH - 120, 10))

        # Draw start message
        if not self.game_started:
            start_text = self.small_font.render("Press SPACE to start!", True, BLACK)
            text_rect = start_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2))
            self.screen.blit(start_text, text_rect)

            esc_text = self.tiny_font.render("Press ESC for menu", True, DARK_GRAY)
            esc_rect = esc_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 40))
            self.screen.blit(esc_text, esc_rect)

        # Draw game over message
        if self.game_over:
            game_over_text = self.font.render("GAME OVER!", True, RED)
            restart_text = self.small_font.render("Press SPACE for menu", True, BLACK)

            go_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 30))
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 20))

            self.screen.blit(game_over_text, go_rect)
            self.screen.blit(restart_text, restart_rect)

            # Show final score
            final_score = self.small_font.render(f"Final Score: {self.score}", True, BLACK)
            final_rect = final_score.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 60))
            self.screen.blit(final_score, final_rect)

        pygame.display.flip()

    def run(self):
        """Main game loop"""
        print("\n" + "="*50)
        print("GAME STARTED - Main loop running")
        print("="*50)
        print("\nControls:")
        print("  In Menu: Press 1/2/3 to select difficulty")
        print("  In Game: Press SPACE to jump")
        print("  Press ESC to return to menu\n")

        running = True
        frame_count = 0
        while running:
            running = self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

            # Debug output every 60 frames (1 second)
            frame_count += 1
            if frame_count % 60 == 0:
                print(f"[Frame {frame_count}] in_menu: {self.in_menu}, game_started: {self.game_started}, pipes: {len(self.pipes)}, score: {self.score}")

        print("\nGame closing...")
        pygame.quit()
        sys.exit()


if __name__ == "__main__":
    print("Initializing Flying Car Game...")
    try:
        game = Game()
        game.run()
    except Exception as e:
        print(f"\n❌ ERROR: {e}")
        import traceback
        traceback.print_exc()
        input("\nPress Enter to exit...")
        sys.exit(1)
