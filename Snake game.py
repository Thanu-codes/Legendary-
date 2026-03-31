import pygame
import random
import sys

# Initialize pygame
pygame.init()

# Set up display
WIDTH, HEIGHT = 400, 600
BLOCK_SIZE = 20
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Snake Game - Tap to Move')

# Colors
GREEN = (34, 139, 34)
RED = (255, 0, 0)
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)

# Snake init
snake = [(100, 100), (80, 100), (60, 100)]
snake_dir = (20, 0)
next_dir = (20, 0)

# Food init - starts at a grid position
food = (random.randint(0, (WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE,
        random.randint(3, (HEIGHT - 150 - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE + 50)

# Score
score = 0
game_active = True
touch_start = None

# Game loop
clock = pygame.time.Clock()
font = pygame.font.SysFont(None, 40)
small_font = pygame.font.SysFont(None, 30)

def draw_snake(snake):
    for segment in snake:
        pygame.draw.rect(screen, GREEN, pygame.Rect(segment[0], segment[1], BLOCK_SIZE, BLOCK_SIZE))
    # Draw head in brighter color
    pygame.draw.rect(screen, (0, 255, 0), pygame.Rect(snake[0][0], snake[0][1], BLOCK_SIZE, BLOCK_SIZE))

def draw_food(pos):
    # Draw food as a bright yellow square (easier to see and detect)
    pygame.draw.rect(screen, YELLOW, pygame.Rect(pos[0], pos[1], BLOCK_SIZE, BLOCK_SIZE))
    pygame.draw.rect(screen, RED, pygame.Rect(pos[0], pos[1], BLOCK_SIZE, BLOCK_SIZE), 3)

def show_score(score):
    text = font.render(f"Score: {score}", True, WHITE)
    screen.blit(text, [10, 10])

def show_instructions():
    inst1 = small_font.render("Swipe to move:", True, BLUE)
    inst2 = small_font.render("Left/Right/Up/Down", True, BLUE)
    screen.blit(inst1, [10, HEIGHT - 130])
    screen.blit(inst2, [10, HEIGHT - 90])

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        # Touch/Mouse down - start of swipe
        elif event.type == pygame.MOUSEBUTTONDOWN:
            touch_start = event.pos
        
        # Touch/Mouse up - end of swipe
        elif event.type == pygame.MOUSEBUTTONUP:
            if touch_start:
                touch_end = event.pos
                
                # Calculate swipe direction
                dx = touch_end[0] - touch_start[0]
                dy = touch_end[1] - touch_start[1]
                
                # Determine which direction had more movement
                if abs(dx) > abs(dy):  # Horizontal swipe
                    if dx > 0:  # Right
                        if snake_dir != (-20, 0):
                            next_dir = (20, 0)
                    else:  # Left
                        if snake_dir != (20, 0):
                            next_dir = (-20, 0)
                else:  # Vertical swipe
                    if dy > 0:  # Down
                        if snake_dir != (0, -20):
                            next_dir = (0, 20)
                    else:  # Up
                        if snake_dir != (0, 20):
                            next_dir = (0, -20)
    
    if game_active:
        snake_dir = next_dir
        
        # Move snake
        new_head = (snake[0][0] + snake_dir[0], snake[0][1] + snake_dir[1])
        
        # Check collision with walls or self
        if (new_head[0] >= WIDTH or new_head[0] < 0 or
            new_head[1] >= HEIGHT - 150 or new_head[1] < 50 or
            new_head in snake):
            game_active = False
        else:
            snake.insert(0, new_head)
            
            # Check if food eaten - EXACT MATCH
            if new_head == food:
                print(f"Food eaten! Score: {score + 1}")  # Debug message
                score += 1
                # Generate new food at grid position
                food = (random.randint(0, (WIDTH - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE,
                        random.randint(3, (HEIGHT - 150 - BLOCK_SIZE) // BLOCK_SIZE) * BLOCK_SIZE + 50)
            else:
                snake.pop()
    
    # Draw everything
    screen.fill(BLACK)
    
    # Draw play area border
    pygame.draw.rect(screen, WHITE, pygame.Rect(0, 50, WIDTH, HEIGHT - 150), 2)
    
    draw_snake(snake)
    draw_food(food)
    show_score(score)
    show_instructions()
    
    if not game_active:
        game_over_text = font.render("GAME OVER!", True, RED)
        score_text = small_font.render(f"Score: {score}", True, WHITE)
        restart_text = small_font.render("Close and rerun to play again", True, WHITE)
        screen.blit(game_over_text, [WIDTH // 2 - 140, HEIGHT // 2 - 60])
        screen.blit(score_text, [WIDTH // 2 - 80, HEIGHT // 2])
        screen.blit(restart_text, [WIDTH // 2 - 150, HEIGHT // 2 + 60])
    
    pygame.display.update()
    clock.tick(10)
