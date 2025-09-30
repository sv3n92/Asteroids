from circleshape import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen, x, y, radius):
        circle = pygame.draw.circle(screen, CircleShape.position, self.radius, 2)

    def update(self, velocity, dt):
        self.position += (self.velocity * dt)
