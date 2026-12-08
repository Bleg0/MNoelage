from character import *
from plateform import *
from map import *

class Level:
    def __init__(self, name):
        self.name = name
        self.map = Map()
        self.camera = Camera()
        self.character = Character()
        self.clock = pygame.time.Clock()

        self.bg = pygame.transform.scale(pygame.image.load("decor/background.png"), (5000,720))

    # Assets
    def add_assets(self):
        return

    def draw(self):
        return

    def run(self, screen):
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
                self.character.move('D')
            if keys[pygame.K_UP]:
                self.character.jump()
            if keys[pygame.K_RIGHT]:
                self.character.move('R')
            if keys[pygame.K_LEFT]:
                self.character.move('L')
            if keys[pygame.K_SPACE]:
                self.character.jump()

            #Physics
            time = pygame.time.get_ticks()
            self.character.fall(map, time)
            self.character.update()

            # Display Background
            screen.blit(self.bg, self.bg.get_rect())

            # Display Assets
            self.camera.center(self.character)
            map.draw(screen, self.camera)
            self.character.draw(screen, self.camera)
            pygame.display.flip()
            self.clock.tick(60)
        return


def level_1() -> Level:
    level = Level("La contrée magique")
    level.run()
    return

def level_2() -> Level:
    return

def level_3() -> Level:
    return