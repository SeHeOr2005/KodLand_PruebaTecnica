import pygame
import random
from src.settings import *

class FastEnemy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.radius = 20
        self.image = pygame.Surface((45, 45), pygame.SRCALPHA)
        # Dibujar triángulo más grande
        points = [(22.5, 0), (0, 45), (45, 45)]
        pygame.draw.polygon(self.image, (255, 100, 100), points)
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 3
        self.direction_x = random.choice([-1, 0, 1])
        self.direction_y = random.choice([-1, 0, 1])
        
        # Evitar que ambas direcciones sean 0
        while self.direction_x == 0 and self.direction_y == 0:
            self.direction_x = random.choice([-1, 0, 1])
            self.direction_y = random.choice([-1, 0, 1])
        
        self.alive = True
        self.move_timer = 0
        self.move_change_interval = random.randint(60, 120)

    def update(self):
        if self.alive:
            self.move_timer += 1
            
            # Cambiar dirección aleatoriamente
            if self.move_timer > self.move_change_interval:
                self.direction_x = random.choice([-1, 0, 1])
                self.direction_y = random.choice([-1, 0, 1])
                
                while self.direction_x == 0 and self.direction_y == 0:
                    self.direction_x = random.choice([-1, 0, 1])
                    self.direction_y = random.choice([-1, 0, 1])
                
                self.move_timer = 0
                self.move_change_interval = random.randint(60, 120)
            
            self.rect.x += self.speed * self.direction_x
            self.rect.y += self.speed * self.direction_y
            
            # Rebotar en los límites
            if self.rect.left < 0 or self.rect.right > WORLD_WIDTH:
                self.direction_x *= -1
            if self.rect.top < 50 or self.rect.bottom > 450:
                self.direction_y *= -1
    
    def kill_enemy(self):
        self.alive = False
        self.image.fill((0, 0, 0, 0))
        self.rect.width = 0
        self.rect.height = 0
