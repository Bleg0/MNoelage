import pygame

class Snowman:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        self.snowballs = []

        # timing

        self.time_last_snowball = 0
        return

    def add_snowball(self):
        self.snowballs.append(Snowball(self.x, self.y))
        return

    def destroy_snowball(self):
        if len(self.snowballs) > 4:
            self.snowballs.pop(0)
        return

    def update(self, time):
        # Launch snowball
        if time - self.time_last_snowball > 3000:
            self.add_snowball()
            self.time_last_snowball = time

        self.destroy_snowball()

        # Update snowball
        for snowball in self.snowballs:
            snowball.update()
        return

    def draw(self, screen, camera):
        color = (255,0,0)
        pygame.draw.rect(screen,color,pygame.Rect(self.x - camera.offset.x , self.y - camera.offset.y, 50, 100))
        for snowball in self.snowballs:
            snowball.draw(screen, camera)
        return

class Snowball:
    def __init__(self, x, y):
        self.x = x
        self.y = y

        self.direction = -1
        self.speed = 7
        return
    
    def update(self):
        self.x += self.direction * self.speed
        return

    def draw(self, screen, camera):
        color = (255,255,255)
        pygame.draw.rect(screen,color,pygame.Rect(self.x - camera.offset.x , self.y - camera.offset.y, 20, 20))
        return