import pygame
from player import Player
from constants import SCREEN_WIDTH, SCREEN_HEIGHT, PLAYER_RADIUS
from logger import log_state

def main():
    
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt=0

    my_player = Player(SCREEN_WIDTH / 2 , SCREEN_HEIGHT /2 , PLAYER_RADIUS) 
   
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        my_player.draw(screen)
        delta_time = clock.tick(60)
        dt=delta_time/1000
        my_player.update(dt)
        pygame.display.flip()

        
        #print(f"delta time = {dt}")

if __name__ == "__main__":
    main()
