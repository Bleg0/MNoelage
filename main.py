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
plt2 = Platform(-800,350)
map.add_plateform(plt)
map.add_plateform(plt2)
c = Character()
camera = Camera()

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
            running = False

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
    c.update()

    # Display Background
    screen.blit(bg, bg.get_rect())

    # Display Assets
    camera.center(c)
    map.draw(screen, camera)
    c.draw(screen, camera)
    pygame.display.flip()
    clock.tick(60)

pygame.quit()
sys.exit()
