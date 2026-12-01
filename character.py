import pygame

class Character :
    def __init__(self):
        self.x = 0
        self.y = 0
        self.image = pygame.transform.scale(pygame.image.load("sprites/lutin/R.png"), (50, 100))

    def draw(self, screen):
        screen.blit(self.image, (self.x,self.y))

    def move(self, direction:str):
        if direction == 'R' :
            self.x += 5
        if direction == 'L':
            self.x -= 5
