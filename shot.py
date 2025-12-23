from circleshape import CircleShape
import pygame
from constants import WHITE,LINE_WIDTH

class Shot(CircleShape):

    def draw(self, screen):
        pygame.draw.circle(screen,WHITE,(self.position.x,self.position.y),self.radius,LINE_WIDTH)
    
    def update(self,dt):
        self.position += self.velocity * dt 