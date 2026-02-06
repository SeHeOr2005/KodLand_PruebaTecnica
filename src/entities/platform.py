
import pygame
from src.settings import *

class Platform(pygame.sprite.Sprite):
    def __init__(self, x, y, w, h, is_ground=False):
        super().__init__()
        self.image = pygame.Surface((w, h))
        self.image.fill(GREEN)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.is_ground = is_ground
