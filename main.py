import pygame
import sys
from character import *
from plateform import *
from map import *
from level import *

# Screen running
numpass, numfail = pygame.init()
screen = pygame.display.set_mode((1280, 720))
pygame.display.set_caption("MNoelage")

level_1(screen)

pygame.quit()
sys.exit()
