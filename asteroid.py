import pygame, random
from logger import log_event
from circleshape import CircleShape
from constants import *

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)



    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    
    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        new_angle = random.uniform(20, 50)
        new_vector = self.velocity.rotate(new_angle)
        new_vector2 = self.velocity.rotate(-(new_angle))
        self.radius -= ASTEROID_MIN_RADIUS

        new_ast1 = Asteroid(self.position.x, self.position.y, self.radius)
        new_ast2 = Asteroid(self.position.x, self.position.y, self.radius)
        new_ast1.velocity = 1.2 * new_vector
        new_ast2.velocity = 1.2 * new_vector2




        