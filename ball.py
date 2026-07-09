import pygame
import sys
import time

pygame.init()
width, height = 800, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption("Safe Bouncing Ball Simulator")

BLACK = (0, 0, 0)
BALL_COLOR = (255, 87, 34) 
ball_radius = 25

x, y = 400, 300
x_speed = 5  
y_speed = 5

start_time = time.time()
clock = pygame.time.Clock()

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    x += x_speed
    y += y_speed

    hit_horizontal = False
    hit_vertical = False

    if x - ball_radius <= 0 or x + ball_radius >= width:
        x_speed = -x_speed
        hit_horizontal = True

    if y - ball_radius <= 0 or y + ball_radius >= height:
        y_speed = -y_speed
        hit_vertical = True

    if hit_horizontal and hit_vertical:
        print("PERFECT CORNER HIT! Closing game.")
        pygame.quit()
        sys.exit()

    if time.time() - start_time > 30:
        print("Took too long! Auto-exiting.")
        pygame.quit()
        sys.exit()

    screen.fill(BLACK)
    pygame.draw.circle(screen, BALL_COLOR, (x, y), ball_radius)
    pygame.display.flip()
    clock.tick(60)
