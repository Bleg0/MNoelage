import pygame
import sys
from character import *
from plateform import *
from map import *

numpass, numfail = pygame.init()
screen = pygame.display.set_mode((1280, 720))
clock = pygame.time.Clock()
pygame.display.set_caption("MNoelage")

bg = pygame.transform.scale(pygame.image.load("decor/background.png"), (5000,720))

# Definition Assets
map = Map()
plt = Platform(200,500)
map.add_plateform(plt)
c = Character()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    dt = clock.tick(60)/1000.0
    
    #Events
    keys = pygame.key.get_pressed()
    if keys[pygame.K_DOWN]:
        c.move('D')
    if keys[pygame.K_UP]:
        c.jump()
    if keys[pygame.K_RIGHT]:
        c.move('R')
    if keys[pygame.K_LEFT]:
        c.move('L')
    if keys[pygame.K_SPACE]:
        c.jump()

    #Physics
    time = pygame.time.get_ticks()
    c.fall(map, time)

    # Display Background
    screen.blit(bg, bg.get_rect())

    # Display Assets
    map.draw(screen)
    c.draw(screen)
    pygame.display.flip()


pygame.quit()
sys.exit()
