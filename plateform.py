import pygame


class Platform :
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.image = pygame.image.load("decor/plateform.png")
        self.size = [self.x, self.y , self.image.get_rect()[2], self.image.get_rect()[3]]

    def draw(self, screen, camera):
        screen.blit(self.image, (self.x,self.y) - camera.offset)
