import pygame
from constants import *
from circleshape import CircleShape
import random
class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.rotation = 0

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, width=LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt
        self.rotation += 20 * dt

    def split(self):
        if self.radius > ASTEROID_MIN_RADIUS:
            for i in range(2):
                new_radius = self.radius / 2
                new_velocity = self.velocity.rotate(random.randint(-30, 30)) * 1.5
                new_asteroid = Asteroid(self.position.x, self.position.y, new_radius)
                new_asteroid.velocity = new_velocity
                new_asteroid.containers = (self.containers)
                new_asteroid.add(self.containers)
        self.kill()