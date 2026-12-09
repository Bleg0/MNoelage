import pygame
from map import *
from plateform import *

class Character :
    def __init__(self):
        self.x = 0
        self.y = 0
        self.P = 8
        self.images = {f'R{k}' : pygame.transform.scale(pygame.image.load(f"sprites/lutin/R{k}.png"), (50, 100)) for k in range(9)}
        self.images.update({f'L{k}' : pygame.transform.scale(pygame.image.load(f"sprites/lutin/L{k}.png"), (50, 100)) for k in range(9)})
        self.size = [50, 100]
        self.colliding = {}

        self.current_image = 0
        self.direction = 'R'

        self.is_jumping = False
        self.start_jump = 0

        self.death = False

    def draw(self, screen, camera):
        if self.direction == 'R':
            screen.blit(self.images.get(f'R{self.current_image}'), (self.x,self.y) - camera.offset)
        else :
            screen.blit(self.images.get(f'L{self.current_image}'), (self.x,self.y)-camera.offset)

    def move(self, direction:str):
        if direction == 'R' and not self.colliding.get('Right') :
            self.x += 7
            if self.direction == 'L':
                self.current_image = 0
                self.direction = 'R'
            else:
                self.current_image = (self.current_image + 1) % 9
        if direction == 'L' and not self.colliding.get('Left'):
            self.x -= 7
            if self.direction == 'R':
                self.current_image = 0
                self.direction = 'L' 
            else:
                self.current_image = (self.current_image + 1) % 9
    
    def jump(self):
        if not self.colliding.get('Down') and not self.colliding.get('Right') and not self.colliding.get('Left'):
            return
        self.is_jumping = True
        self.start_jump = pygame.time.get_ticks()

    def fall(self, map, time):
        self.collide(map)
        if time - self.start_jump > 200:
            self.is_jumping = False
        if self.is_jumping and not self.colliding.get('Up'):
            self.y -= 15
        if not self.colliding.get('Down') and not self.is_jumping:
            self.y += self.P
        if self.y > 800:
            self.death = True

    def update(self):
        return

    def animate(self, time):
        return
    
    def collide(self, map : Map):
        boxes = map.get_boxes()
        self.colliding['Down'] = False
        self.colliding['Right'] = False
        self.colliding['Up'] = False
        self.colliding['Left'] = False
        for boxe in boxes:
            if (abs(self.y + self.size[1] - boxe[1]) < 5) and (self.x < boxe[0] + boxe[2]) and (self.x + self.size[0] > boxe[0]) :
                self.colliding['Down'] = True
            if abs(self.x + self.size[0] - boxe[0]) < 5 and self.y > boxe[1] - self.size[1] and self.y < boxe[1] + boxe[3]:
                self.colliding['Right'] = True
            if (abs(self.y - boxe[1] - boxe[3]) < 5) and (self.x < boxe[0] + boxe[2]) and (self.x + self.size[0] > boxe[0]) :
                self.colliding['Up'] = True
            if abs(self.x - boxe[0] - boxe[2]) < 5 and self.y > boxe[1] - self.size[1] and self.y < boxe[1] + boxe[3]:
                self.colliding['Left'] = True
            
            
