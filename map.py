import pygame
from character import *
from plateform import *
from snowman import *

class Map :
    def __init__(self):
        self.env_plateform = []
        self.env_snowman = []

    def add_plateform(self, plateform : Platform):
        self.env_plateform.append(plateform)

    def add_snowman(self, snowman : Snowman):
        self.env_snowman.append(snowman)

    def get_boxes(self):
        boxes = []
        for plateform in self.env_plateform:
            boxes.append(plateform.size)
        return boxes

    def draw(self, screen, camera:Camera):
        for plateform in self.env_plateform:
            plateform.draw(screen, camera)
        for snowman in self.env_snowman:
            snowman.draw(screen, camera)

    def update(self, time):
        for snowman in self.env_snowman:
            snowman.update(time)


class Camera:
    def __init__(self):
        self.offset = pygame.Vector2(0,0)
    
    def center(self, target):
        offset = pygame.Vector2(target.x - 1280//2, target.y - 720//2)
        if self.offset.x - offset.x > 200:
            self.offset -= (5,0)
        if self.offset.x - offset.x < -200:
            self.offset += (5,0) 
        return

