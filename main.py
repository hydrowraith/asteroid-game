import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
import sys

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    running = True
    clock = pygame.time.Clock()
    dt = 0.0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # Player is the name of the class, not an instance of it
    # This must be done before any Player objects are created
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, updatable, drawable)
    asteroid_field = AsteroidField()

    andy = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))


    while running:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        #1ST FILL THE STAGE
        screen.fill("black")

        #2ND UPDATE PEOPLE AND ASTEROIDS
        for ups in updatable:
            ups.update(dt)

        for asteroid in asteroids:
            #HIT ANDY(AKA PLAYER)
            if andy.collides_with(asteroid):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
            #HITS SHOOT(AKA BULLETS)
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()


        #3RD DRAW THE PEOPLE AND ASTEROIDS
        for drew in drawable:
            drew.draw(screen)
            

        #4TH RENDER THE GAME
        pygame.display.flip()
        dt = clock.tick(60) / 1000



if __name__ == "__main__":
    main()
