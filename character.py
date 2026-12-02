import pygame
from map import *
from plateform import *

class Character :
    def __init__(self):
        self.x = 0
        self.y = 0
        self.P = 5
        self.image = pygame.transform.scale(pygame.image.load("sprites/lutin/R.png"), (50, 100))
        self.size = [50, 100]
        self.colliding = {}

        self.is_jumping = False
        self.start_jump = 0

    def draw(self, screen):
        screen.blit(self.image, (self.x,self.y))

    def move(self, direction:str):
        if direction == 'R' :
            self.x += 5
        if direction == 'L':
            self.x -= 5
    
    def jump(self):
        if not self.colliding.get('Down'):
            return
        self.is_jumping = True
        self.start_jump = pygame.time.get_ticks()

    def fall(self, map, time):
        self.collide(map)
        if time - self.start_jump > 200:
            self.is_jumping = False
        if self.is_jumping:
            self.y -= 10
        if not self.colliding.get('Down') and not self.is_jumping:
            self.y += self.P

    def collide(self, map : Map):
        boxes = map.get_boxes()
        for boxe in boxes:
            print((self.x, boxe[0]))
            if (abs(self.y + self.size[1] - boxe[1]) < 5) and (self.x < boxe[0] + boxe[2]) and (self.x + self.size[0] > boxe[0]) :
                self.colliding['Down'] = True
            else :
                self.colliding['Down'] = False
