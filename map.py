import pygame
from character import *
from plateform import *

class Map :
    def __init__(self):
        self.env_plateform = []

    def add_plateform(self, plateform : Platform):
        self.env_plateform.append(plateform)

    def get_boxes(self):
        boxes = []
        for plateform in self.env_plateform:
            boxes.append(plateform.size)
        return boxes

    def draw(self, screen):
        for plateform in self.env_plateform:
            plateform.draw(screen)

