from circleshape import CircleShape
import constants
import pygame
class Shot(CircleShape):
    def __init__(self, x, y, rotation):
        super().__init__(x, y, constants.SHOT_RADIUS)
        self.rotation = rotation
        self.radius = constants.SHOT_RADIUS

    def update(self, dt):
        self.position.x += constants.PLAYER_SHOOT_SPEED * dt * pygame.math.Vector2(0, 1).rotate(self.rotation).x
        self.position.y += constants.PLAYER_SHOOT_SPEED * dt * pygame.math.Vector2(0, 1).rotate(self.rotation).y
    
    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius)