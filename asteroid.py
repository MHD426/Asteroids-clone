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
        self.position += (self.velocity * dt)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            splitAngle1 = random.uniform(20,50)
            splitAngle2 = -1 * random.uniform(20,50)
            split1vel = self.velocity.rotate(splitAngle1)
            split2vel = self.velocity.rotate(splitAngle2)
            splitRad = self.radius - ASTEROID_MIN_RADIUS
            split1 = Asteroid(self.position[0], self.position[1], splitRad)
            split2 = Asteroid(self.position[0], self.position[1], splitRad)
            split1.velocity = split1vel * 1.2
            split2.velocity = split2vel
