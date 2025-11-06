import pygame
import random
from constants import *
from logger import log_event

from circleshape import CircleShape

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, 2)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return 
        else:   
            log_event("asteroid_split")
            angle = random.uniform(20, 50)
            self.velocity = self.velocity.rotate(angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS
            asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
            asteroid1.velocity = self.velocity * 1.2 

            asteroid2 = Asteroid(self.position, self.position.y, new_radius)
            asteroid2.velocity = self.velocity.rotate(-angle) * 1.2
