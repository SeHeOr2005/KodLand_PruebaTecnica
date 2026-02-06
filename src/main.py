import pygame
from src.settings import *
from src.menu import main_menu, difficulty_menu
from src.level import run_level

def main():
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(TITLE)
    clock = pygame.time.Clock()

    while True:
        if not main_menu(screen, clock):
            break
        
        # Mostrar menú de dificultad
        lives = difficulty_menu(screen, clock)
        if lives is None:  # Si presiona ESC en el menú de dificultad
            continue
        
        # Ejecutar nivel con las vidas seleccionadas
        run_level(screen, clock, lives)

    pygame.quit()

if __name__ == "__main__":
    main()
