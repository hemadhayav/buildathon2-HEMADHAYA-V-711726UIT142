import pygame
import random

pygame.init()

# Screen settings
WIDTH = 800
HEIGHT = 600

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball Game")

clock = pygame.time.Clock()

# Colours
WHITE = (255, 255, 255)
BLACK = (20, 20, 35)
YELLOW = (255, 200, 0)
BLUE = (0, 150, 255)

# Player bar
player_width = 120
player_height = 20
player_x = 340
player_y = 550
player_speed = 8

# Ball
ball_radius = 15
ball_x = random.randint(30, 770)
ball_y = 30
ball_speed = 5

# Score
score = 0
miss = 0

font = pygame.font.SysFont(None, 36)

running = True

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Keyboard controls
    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT]:
        player_x -= player_speed

    if keys[pygame.K_RIGHT]:
        player_x += player_speed

    # Keep bar inside screen
    player_x = max(0, min(player_x, WIDTH - player_width))

    # Move ball
    ball_y += ball_speed

    # Player rectangle
    player = pygame.Rect(
        player_x, player_y,
        player_width, player_height
    )

    # Ball rectangle
    ball = pygame.Rect(
        ball_x - ball_radius,
        ball_y - ball_radius,
        ball_radius * 2,
        ball_radius * 2
    )

    # Catch the ball
    if player.colliderect(ball):
        score += 1
        ball_x = random.randint(30, 770)
        ball_y = 30

    # Miss the ball
    if ball_y > HEIGHT:
        miss += 1
        ball_x = random.randint(30, 770)
        ball_y = 30

    # Background
    screen.fill(BLACK)

    # Draw ball
    pygame.draw.circle(
        screen, YELLOW,
        (ball_x, ball_y), ball_radius
    )

    # Draw player bar
    pygame.draw.rect(
        screen, BLUE, player
    )

    # Display score
    score_text = font.render(
        "Score: " + str(score),
        True, WHITE
    )

    miss_text = font.render(
        "Miss: " + str(miss),
        True, WHITE
    )

    screen.blit(score_text, (20, 20))
    screen.blit(miss_text, (680, 20))

    pygame.display.update()

    clock.tick(60)

pygame.quit()