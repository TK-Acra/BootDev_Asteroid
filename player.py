import pygame
from circleshape import CircleShape
from constants import PLAYER_RADIUS,LINE_WIDTH,PLAYER_TURN_SPEED,PLAYER_SPEED,SHOT_RADIUS,PLAYER_SHOOT_SPEED,PLAYER_SHOOT_COOLDOWN_SECONDS
from shot import Shot

class Player(CircleShape):

    def __init__(self,x,y):
        super().__init__(x,y,PLAYER_RADIUS)
        self.rotation = 0
        self.shot_cooldown = 0

    def rotate(self,dt):
        self.rotation += PLAYER_TURN_SPEED * dt
    # in the Player class
    def triangle(self):
        forward = pygame.Vector2(0, 1).rotate(self.rotation)
        right = pygame.Vector2(0, 1).rotate(self.rotation + 90) * self.radius / 1.5
        a = self.position + forward * self.radius
        b = self.position - forward * self.radius - right
        c = self.position - forward * self.radius + right
        return [a, b, c]
    
    def move(self,dt): 
        unit_vector = pygame.Vector2(0, 1)
        rotated_vector = unit_vector.rotate(self.rotation)
        rotated_with_speed_vector = rotated_vector * PLAYER_SPEED * dt
        self.position += rotated_with_speed_vector

    def shoot(self):
        if self.shot_cooldown > 0:
            return 
        new_shot = Shot(self.position.x, self.position.y,SHOT_RADIUS)
        new_shot_dir = pygame.Vector2(0, 1)        
        new_shot_dir = new_shot_dir.rotate(self.rotation)
        new_shot_dir *= PLAYER_SHOOT_SPEED
        new_shot.velocity = new_shot_dir
        self.shot_cooldown = PLAYER_SHOOT_COOLDOWN_SECONDS
        
    
    def draw(self, screen):
        points = self.triangle()
        pygame.draw.polygon(screen,"white",points,LINE_WIDTH)

    def update(self, dt):
        keys = pygame.key.get_pressed()

        if keys[pygame.K_a]:
                self.rotate(-dt)
        if keys[pygame.K_d]:
                self.rotate(dt)
        if keys[pygame.K_s]:
                self.move(-dt)
        if keys[pygame.K_w]:
                self.move(dt)
        if keys[pygame.K_SPACE]:
                self.shoot()
        self.shot_cooldown -= dt
        if self.shot_cooldown < 0:
            self.shot_cooldown = 0