import pygame
import random
import sys

# Initialize Pygame
pygame.init()

# Screen dimensions
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
YELLOW = (255, 255, 0)
GREEN = (0, 200, 0)
RED = (200, 0, 0)

# Create screen
screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption("Flappy Bird")
clock = pygame.time.Clock()

# Bird class
class Bird(pygame.sprite.Sprite):
    def __init__(self):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill(YELLOW)
        self.rect = self.image.get_rect()
        self.rect.center = (SCREEN_WIDTH // 4, SCREEN_HEIGHT // 2)
        self.velocity = 0
        self.gravity = 0.5
        self.flap_strength = -10

    def update(self):
        # Apply gravity
        self.velocity += self.gravity
        self.rect.y += self.velocity

        # Limit falling speed
        if self.velocity > 10:
            self.velocity = 10

        # Keep bird on screen (top and bottom)
        if self.rect.top < 0:
            self.rect.top = 0
        if self.rect.bottom > SCREEN_HEIGHT:
            self.rect.bottom = SCREEN_HEIGHT

    def flap(self):
        self.velocity = self.flap_strength


# Pipe class
class Pipe(pygame.sprite.Sprite):
    def __init__(self, x, gap_y):
        super().__init__()
        self.gap_size = 120
        self.pipe_width = 60
        self.speed = 5

        # Create surface for the pipe
        self.image = pygame.Surface((self.pipe_width, SCREEN_HEIGHT))
        self.image.fill(GREEN)
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = 0

        # Store gap position
        self.gap_y = gap_y
        self.scored = False

    def update(self):
        self.rect.x -= self.speed

    def draw(self, surface):
        # Draw top pipe
        pygame.draw.rect(surface, GREEN, (self.rect.x, 0, self.pipe_width, self.gap_y))
        # Draw bottom pipe
        pygame.draw.rect(surface, GREEN, (self.rect.x, self.gap_y + self.gap_size, self.pipe_width, SCREEN_HEIGHT))

    def check_collision(self, bird):
        # Check if bird hits pipes
        if bird.rect.left < self.rect.right and bird.rect.right > self.rect.left:
            if bird.rect.top < self.gap_y or bird.rect.bottom > self.gap_y + self.gap_size:
                return True
        return False

    def check_scored(self, bird):
        # Check if bird passed the pipe
        if not self.scored and bird.rect.centerx > self.rect.centerx:
            self.scored = True
            return True
        return False


# Game class
class Game:
    def __init__(self):
        self.bird = Bird()
        self.pipes = pygame.sprite.Group()
        self.score = 0
        self.game_over = False
        self.pipe_spawn_counter = 0
        self.pipe_spawn_rate = 100  # Spawn a pipe every 100 frames
        self.font = pygame.font.Font(None, 36)
        self.title_font = pygame.font.Font(None, 72)

    def spawn_pipe(self):
        min_gap_y = 50
        max_gap_y = SCREEN_HEIGHT - 170
        gap_y = random.randint(min_gap_y, max_gap_y)
        pipe = Pipe(SCREEN_WIDTH, gap_y)
        self.pipes.add(pipe)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if self.game_over:
                        self.__init__()  # Restart game
                    else:
                        self.bird.flap()
        return True

    def update(self):
        if self.game_over:
            return

        self.bird.update()

        # Spawn pipes
        self.pipe_spawn_counter += 1
        if self.pipe_spawn_counter >= self.pipe_spawn_rate:
            self.spawn_pipe()
            self.pipe_spawn_counter = 0

        # Update pipes
        for pipe in self.pipes:
            pipe.update()

            # Check collision
            if pipe.check_collision(self.bird):
                self.game_over = True

            # Check if bird scored
            if pipe.check_scored(self.bird):
                self.score += 1

        # Remove off-screen pipes
        self.pipes = pygame.sprite.Group([p for p in self.pipes if p.rect.right > 0])

        # Check if bird fell
        if self.bird.rect.bottom >= SCREEN_HEIGHT:
            self.game_over = True

    def draw(self):
        screen.fill(WHITE)

        # Draw pipes
        for pipe in self.pipes:
            pipe.draw(screen)

        # Draw bird
        screen.blit(self.bird.image, self.bird.rect)

        # Draw score
        score_text = self.font.render(f"Score: {self.score}", True, BLACK)
        screen.blit(score_text, (10, 10))

        # Draw game over message
        if self.game_over:
            game_over_text = self.title_font.render("GAME OVER", True, RED)
            restart_text = self.font.render("Press SPACE to restart", True, BLACK)
            game_over_rect = game_over_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 - 50))
            restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT // 2 + 50))
            screen.blit(game_over_text, game_over_rect)
            screen.blit(restart_text, restart_rect)

        pygame.display.flip()


# Main game loop
def main():
    game = Game()
    running = True

    while running:
        running = game.handle_events()
        game.update()
        game.draw()
        clock.tick(60)  # 60 FPS

    pygame.quit()
    sys.exit()


if __name__ == "__main__":
    main()
