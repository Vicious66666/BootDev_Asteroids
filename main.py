import pygame
from player import Player
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state

def main():
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt=0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)

    my_player = Player(SCREEN_WIDTH / 2 , SCREEN_HEIGHT /2 , PLAYER_RADIUS) 
   
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        for thing in drawable:
            thing.draw(screen)
        delta_time = clock.tick(60)
        dt=delta_time/1000
        for thing in updatable:
            thing.update(dt)
        pygame.display.flip()

        
        #print(f"delta time = {dt}")

if __name__ == "__main__":
    main()
