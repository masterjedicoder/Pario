import pygame, sys
from Settings import *
from Level import Level
from Game_data import level_0

# Pygame Setup
pygame.init()
screen = pygame.display.set_mode((screen_width, screen_hieght))
clock = pygame.time.Clock()
bg_color = (0, 0, 0)
level = Level(level_0,screen)


while  True:
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(bg_color)
    level.run()

    pygame.display.update()
    clock.tick(60)