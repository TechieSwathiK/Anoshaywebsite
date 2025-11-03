import pygame
import random
import math

# Initialize Pygame
pygame.init()
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Smart Dot")

# Colors
WHITE = (255, 255, 255)
RED = (255, 0, 0)
BLUE = (0, 0, 255)

# Player and AI Dot
player = pygame.Rect(300, 200, 30, 30)
dot = pygame.Rect(random.randint(0, WIDTH), random.randint(0, HEIGHT), 20, 20)

# AI Learning Parameters
avoidance_factor = 0.05

# Game Loop
clock = pygame.time.Clock()
running = True
while running:
    screen.fill(WHITE)
    pygame.draw.rect(screen, RED, player)
    pygame.draw.rect(screen, BLUE, dot)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
   # Player Movement
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT]: player.x -= 5
    if keys[pygame.K_RIGHT]: player.x += 5
    if keys[pygame.K_UP]: player.y -= 5
    if keys[pygame.K_DOWN]: player.y += 5

    # AI Dot Movement (learns to avoid player)
    dx = dot.x - player.x
    dy = dot.y - player.y
    distance = math.hypot(dx, dy)

    if distance < 100:
        dot.x += int(avoidance_factor * dx)
        dot.y += int(avoidance_factor * dy)
    else:
        dot.x += random.choice([-2, 0, 2])
        dot.y += random.choice([-2, 0, 2])
    # Keep dot in bounds
    dot.x = max(0, min(WIDTH - dot.width, dot.x))
    dot.y = max(0, min(HEIGHT - dot.height, dot.y))

    # Collision Detection
    if player.colliderect(dot):
        print("Caught the dot!")
        dot.x, dot.y = random.randint(0, WIDTH), random.randint(0, HEIGHT)
        avoidance_factor += 0.01  # Dot learns to avoid better

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
