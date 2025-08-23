import pygame
from constants import *
from circleshape import *
from player import *
from asteroid import *
from asteroidfield import *
import sys
from shot import *


def main():
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    FPS = pygame.time.Clock()
    dt = 0
    asteroide = pygame.sprite.Group()
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroide, drawable, updatable)
    AsteroidField.containers = updatable
    Shot.containers = (shots, drawable, updatable)
    Spieler = Player(SCREEN_WIDTH  / 2, SCREEN_HEIGHT / 2)
    Meteore = AsteroidField()

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        updatable.update(dt)

        for stein in asteroide:
            if stein.collide(Spieler):
                print("du bist tot")
                sys.exit()
            for s in shots:
                if s.collide(stein):
                    s.kill()
                    stein.split()

        screen.fill("black")

        for sache in drawable:
            sache.draw(screen)

        pygame.display.flip()

        # limit the framerate to 60 FPS
        dt = FPS.tick(60) / 1000


if __name__ == "__main__":
    main()