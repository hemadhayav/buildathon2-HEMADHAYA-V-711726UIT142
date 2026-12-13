import pygame
import random

pygame.init()

WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Catch the Ball")

clock = pygame.time.Clock()

player = pygame.Rect(350, 540, 100, 20)
ball_x = random.randint(20, 780)
ball_y = 0
ball_radius = 15
ball_speed = 5

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    if keys[pygame.K_LEFT] and player.left > 0:
        player.x -= 7

    if keys[pygame.K_RIGHT] and player.right < WIDTH:
        player.x += 7

    ball_y += ball_speed

    if ball_y > HEIGHT:
        ball_x = random.randint(20, 780)
        ball_y = 0

    screen.fill((20, 20, 35))

    pygame.draw.circle(screen, (255, 200, 0),
                       (ball_x, ball_y), ball_radius)

    pygame.draw.rect(screen, (0, 200, 255), player)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()