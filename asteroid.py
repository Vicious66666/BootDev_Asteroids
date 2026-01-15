import pygame
import random
from circleshape import CircleShape
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
class Asteroid(CircleShape):
    
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)
    def update(self, dt):
        self.position += self.velocity * dt
    
    
        
    def split(self):
        pygame.sprite.Sprite.kill(self)
        if self.radius <= ASTEROID_MIN_RADIUS:
            pass
        else:
            log_event("asteroid_split")
            random_angle = random.uniform(20, 50)
            rotated_vector1 = self.velocity.rotate(random_angle)
            
            

            rotated_vector2 = self.velocity.rotate(-random_angle)
            #rotated_with_speed_vector = rotated_vector * self.velocity
            #vector2 = rotated_with_speed_vector

            new_radius = self.radius - ASTEROID_MIN_RADIUS
            my_asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
            my_asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)

            my_asteroid1.velocity = rotated_vector1 * 1.2
            my_asteroid2.velocity = rotated_vector2 * 1.2
            
