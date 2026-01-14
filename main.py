import pygame
import sys
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state, log_event

def main():
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt=0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    Shot.containers = (shots, drawable, updatable)
    
    AsteroidField.containers = updatable
    my_asteroidfield = AsteroidField()
    my_player = Player(SCREEN_WIDTH / 2 , SCREEN_HEIGHT /2 , PLAYER_RADIUS) 
   
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        
        delta_time = clock.tick(60)
        dt=delta_time/1000
        for thing in updatable:
            thing.update(dt)
        for thing in asteroids:
            if thing.collides_with(my_player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
        for thing in asteroids:
            for thing2 in shots:

                if thing.collides_with(thing2):
                    log_event("asteroid_shot")
                    pygame.sprite.Sprite.kill(thing)
                    pygame.sprite.Sprite.kill(thing2)
        for thing in drawable:
            thing.draw(screen)
        pygame.display.flip()

        
     

if __name__ == "__main__":
    main()
