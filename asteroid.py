from circleshape import *
import pygame

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.position = pygame.Vector2(x, y)

    def draw(self, screen):
        return pygame.draw.circle(screen,(255, 255, 255) ,(int(self.position.x), int(self.position.y)) ,self.radius, 2)

    def update(self, dt):
        self.position += (self.velocity * dt)
