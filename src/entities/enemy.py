import pygame
from src.settings import *

class Enemy(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.radius = 22
        self.image = pygame.Surface((44, 44), pygame.SRCALPHA)
        pygame.draw.circle(self.image, BLUE, (22, 22), self.radius)
        self.rect = self.image.get_rect(center=(x, y))
        self.speed = 2
        self.direction = 1
        self.alive = True

    def update(self):
        if self.alive:
            self.rect.x += self.speed * self.direction
            if self.rect.left < 0 or self.rect.right > WORLD_WIDTH:
                self.direction *= -1
    
    def kill_enemy(self):
        self.alive = False
        self.image.fill((0, 0, 0, 0))
        self.rect.width = 0
        self.rect.height = 0
