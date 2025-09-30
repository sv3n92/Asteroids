from constants import *
from player import *
from asteroid import *
from asteroidfield import *
import pygame


def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    AsteroidField()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    player = Player(x=SCREEN_WIDTH / 2, y=SCREEN_HEIGHT / 2)
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill((0, 0, 0))
        updatables.update(dt)
        for item in drawables:
            item.draw(screen)
        pygame.display.flip()
        ms = clock.tick(60)
        dt = ms / 1000
        
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

updatables = pygame.sprite.Group()
drawables = pygame.sprite.Group()
asteroids = pygame.sprite.Group()
    
Player.containers = (updatables, drawables)
Asteroid.containers = (asteroids, updatables, drawables)
Asteroidfield.containers = (updatable)

if __name__ == "__main__":
    main()
