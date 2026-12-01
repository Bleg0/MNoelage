import pygame
import sys
from character import *

numpass, numfail = pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
pygame.display.set_caption("MNoelage")

bg = pygame.transform.scale(pygame.image.load("decor/background.png"), (5000,720))

c = Character()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    #Events
    keys = pygame.key.get_pressed()
    if keys[pygame.K_DOWN]:
        c.move('D')
    if keys[pygame.K_UP]:
        c.move('U')
    if keys[pygame.K_RIGHT]:
        c.move('R')
    if keys[pygame.K_LEFT]:
        c.move('L')

    # Display Background
    screen.blit(bg, bg.get_rect())

    # Display Assets
    c.draw(screen)
    pygame.display.flip()
    clock.tick(60)


pygame.quit()
sys.exit()
