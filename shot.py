import pygame
from circleshape import *
from constants import *

class Shot(CircleShape):

    def __init__(self, x, y):
        super().__init__(x, y, SHOT_RADIUS)
        self.circle_color = "green" 

    def draw(self, screen):
        pygame.draw.circle(screen, self.circle_color, self.position, self.radius, LINE_WIDTH)
        
    def update(self, dt):
        self.position += self.velocity * dt
     
