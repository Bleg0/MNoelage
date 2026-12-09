from character import *
from plateform import *
from map import *
from snowman import *

class Level:
    def __init__(self, name):
        self.name = name
        self.map = Map()
        self.camera = Camera()
        self.character = Character()
        self.clock = pygame.time.Clock()

        self.bg = pygame.transform.scale(pygame.image.load("decor/background.png"), (5000,720))

    def title_animation(self, screen):
        pygame.font.init()
        my_font = pygame.font.SysFont('Comic Sans MS', 48)
        text_surface = my_font.render('Level 1', False, (255, 255, 255))
        screen.blit(text_surface, (0,0))

    def draw_bg(self, screen, camera):
        screen.blit(self.bg, -camera.offset//7)
        return

    def run(self, screen):
        running = True
        while running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                    running = False

            if self.character.death:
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
            self.character.fall(self.map, time)
            self.character.update()
            self.map.update(time)

            # Display Background
            self.draw_bg(screen, self.camera)
            #screen.blit(self.bg, self.bg.get_rect())

            # Display Assets
            self.camera.center(self.character)
            self.map.draw(screen, self.camera)
            self.character.draw(screen, self.camera)
            pygame.display.flip()
            self.clock.tick(60)
        return


def level_1(screen) -> Level:
    level = Level("La contrée magique")

    # Génération des plateform
    plt = Platform(800,500)
    plt2 = Platform(-400,500)
    sn = Snowman(1000,400)
    level.map.add_plateform(plt)
    level.map.add_plateform(plt2)
    level.map.add_snowman(sn)
    level.run(screen)
    return

def level_2() -> Level:
    return

def level_3() -> Level:
    return