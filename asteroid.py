import random

from logger import log_event
import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH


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
        angle = random.uniform(20, 50)

        ast1_vector = self.velocity.rotate(angle)
        ast2_vector = self.velocity.rotate(-angle)
        ast_radius = self.radius - ASTEROID_MIN_RADIUS

        ast1 = Asteroid(self.position.x, self.position.y, ast_radius)
        ast2 = Asteroid(self.position.x, self.position.y, ast_radius)
        ast1.velocity = ast1_vector * 1.2
        ast2.velocity = ast2_vector * 1.2
