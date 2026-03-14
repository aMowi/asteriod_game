from circleshape import CircleShape 
import pygame
from constants import LINE_WIDTH, ASTEROID_MIN_RADIUS
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        
        log_event("asteroid_split")
        ranNum = random.uniform(20, 50)
        fst_vec = self.velocity.rotate(ranNum)
        scd_vec = self.velocity.rotate(-ranNum)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        fst_asteroid = Asteroid(self.position.x, self.position.y,new_radius)
        scd_asteroid = Asteroid(self.position.x, self.position.y,new_radius)
        fst_asteroid.velocity = fst_vec * 1.2
        scd_asteroid.velocity = scd_vec * 1.2


    
       