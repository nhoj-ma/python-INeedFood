import pygame, sys, random
from pygame.locals import *

pygame.init()

# Colours
BACKGROUND = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
# Game Setup
FPS = 60
fpsClock = pygame.time.Clock()
WINDOW_WIDTH = 1280
WINDOW_HEIGHT = 720
Window = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
##set caption of the game window
pygame.display.set_caption('I Need Food!')
character1 = pygame.image.load(r"tile53.png")


while True:

    Window.blit(character1, (100,100))
    pygame.display.update()
