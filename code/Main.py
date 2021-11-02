import pygame, sys, tkinter
from Settings import *
from Level import Level

# Pygame Setup
pygame.init()
screen = pygame.display.set_mode((screen_width, screen_height))
clock = pygame.time.Clock()
level = Level(level_map,screen)
bg_color = (0, 0, 0)


while  True:
    for event in pygame.event.get(): 
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    screen.fill(bg_color)
    level.run()

    pygame.display.update()
    clock.tick(60)