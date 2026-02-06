import pygame
from src.settings import *

class Player(pygame.sprite.Sprite):
    def __init__(self, x, y):
        super().__init__()
        self.image = pygame.Surface((40, 40))
        self.image.fill(RED)
        self.rect = self.image.get_rect(topleft=(x, y))
        self.normal_height = 40
        self.crouch_height = 20

        self.vel_x = 0
        self.vel_y = 0
        self.on_ground = False
        self.crouching = False
        self.max_fall_speed = 20
        self.pass_platform = False
        self.current_platform = None
        self.invulnerable = False
        self.invulnerable_timer = 0

    def handle_input(self):
        keys = pygame.key.get_pressed()
        self.vel_x = 0

        if keys[pygame.K_a]:
            self.vel_x = -6
        if keys[pygame.K_d]:
            self.vel_x = 6
        if keys[pygame.K_SPACE] and self.on_ground:
            self.vel_y = -13
        
        if keys[pygame.K_LCTRL] and self.on_ground:
            self.crouching = True
        else:
            self.crouching = False
        
        # Bajar de plataformas aéreas con S
        if keys[pygame.K_s]:
            self.pass_platform = True
        else:
            self.pass_platform = False

    def update_appearance(self):
        old_x = self.rect.x
        old_bottom = self.rect.bottom
        
        # Efecto de parpadeo si es invulnerable
        if self.invulnerable and self.invulnerable_timer % 10 < 5:
            # No dibujar el cubo (parpadeo)
            if self.crouching:
                self.image = pygame.Surface((40, self.crouch_height), pygame.SRCALPHA)
            else:
                self.image = pygame.Surface((40, self.normal_height), pygame.SRCALPHA)
        else:
            if self.crouching:
                self.image = pygame.Surface((40, self.crouch_height))
                self.image.fill(YELLOW)
                self.draw_face(20, 10)
            else:
                self.image = pygame.Surface((40, self.normal_height))
                self.image.fill(RED)
                self.draw_face(20, 20)
        
        self.rect = self.image.get_rect()
        self.rect.x = old_x
        self.rect.bottom = old_bottom
    
    def draw_face(self, center_x, center_y):
        # Ojos
        pygame.draw.circle(self.image, BLACK, (center_x - 8, center_y - 5), 3)
        pygame.draw.circle(self.image, BLACK, (center_x + 8, center_y - 5), 3)
        # La boca se dibuja en level.py según el score

    def apply_gravity(self):
        self.vel_y += GRAVITY
        if self.vel_y > self.max_fall_speed:
            self.vel_y = self.max_fall_speed
        self.rect.y += self.vel_y

    def update(self, platforms):
        self.handle_input()
        self.update_appearance()

        self.rect.x += self.vel_x

        self.apply_gravity()
        self.on_ground = False
        
        # Actualizar timer de invulnerabilidad
        if self.invulnerable:
            self.invulnerable_timer -= 1
            if self.invulnerable_timer <= 0:
                self.invulnerable = False

        for platform in platforms:
            if self.rect.colliderect(platform.rect):
                if self.vel_y > 0:
                    # Si presiona S y está en una plataforma aérea (no el suelo)
                    if self.pass_platform and not platform.is_ground:
                        # Pasar la plataforma, no colisionar
                        continue
                    
                    # Colisionar normalmente
                    self.rect.bottom = platform.rect.top
                    self.vel_y = 0
                    self.on_ground = True
                    self.current_platform = platform
    
    def activate_invulnerability(self, duration=120):
        """Activa invulnerabilidad por un tiempo (frames)"""
        self.invulnerable = True
        self.invulnerable_timer = duration
