import pygame
import os
from src.settings import *

def draw_player_face(surface, x, y, size, happiness=100):
    """Dibuja un cubo feliz con cara"""
    # Cubo
    pygame.draw.rect(surface, RED, (x - size//2, y - size//2, size, size))
    
    # Ojos
    pygame.draw.circle(surface, BLACK, (x - size//4, y - size//4), 3)
    pygame.draw.circle(surface, BLACK, (x + size//4, y - size//4), 3)
    
    # Boca según nivel de felicidad
    mouth_y = y + size//4
    if happiness >= 100:
        # Boca muy feliz
        pygame.draw.arc(surface, BLACK, (x - 8, mouth_y - 6, 16, 12), 3.14, 6.28, 2)

def draw_enemy(surface, x, y, size, enemy_type="circle"):
    """Dibuja un enemigo"""
    if enemy_type == "circle":
        pygame.draw.circle(surface, BLUE, (x, y), size)
    else:  # triangle
        points = [(x, y - size), (x - size, y + size), (x + size, y + size)]
        pygame.draw.polygon(surface, (255, 100, 100), points)

def draw_platforms(surface, offset_x):
    """Dibuja plataformas de fondo"""
    platforms_coords = [
        (100, 380, 100, 20),
        (250, 340, 100, 20),
        (400, 300, 100, 20),
        (150, 280, 100, 20),
        (300, 240, 100, 20),
        (450, 200, 100, 20),
        (200, 150, 90, 20),
        (350, 120, 90, 20),
    ]
    
    for x, y, w, h in platforms_coords:
        screen_x = (x + offset_x) % WIDTH
        pygame.draw.rect(surface, GREEN, (screen_x, y, w, h))
        # Si la plataforma se envuelve, dibujarla también del otro lado
        if screen_x + w > WIDTH:
            pygame.draw.rect(surface, GREEN, (screen_x - WIDTH, y, w, h))

def main_menu(screen, clock):
    # Cargar y reproducir música del menú
    music_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets', 'sounds', 'Mmenu.mp3')
    if os.path.exists(music_path):
        pygame.mixer.music.load(music_path)
        pygame.mixer.music.play(-1)  # -1 = loop infinito
    
    font = pygame.font.SysFont(None, 60)
    small = pygame.font.SysFont(None, 30)
    
    # Variables de animación
    player_x = 100
    player_y = 320  # Cubo más arriba
    player_speed = 2
    enemies_x = [750, 800, 850]
    enemies_y = 380  # Enemigos más abajo
    enemies_speed = 2
    platform_offset = 0
    platform_speed = 0.5

    while True:
        clock.tick(FPS)
        
        # Actualizar posiciones
        player_x += player_speed
        if player_x < 50 or player_x > WIDTH - 50:
            player_speed *= -1
        
        for i in range(len(enemies_x)):
            enemies_x[i] += enemies_speed
            if enemies_x[i] < 50 or enemies_x[i] > WIDTH - 50:
                enemies_speed *= -1
        
        # Evitar colisión entre jugador y enemigos
        player_rect = pygame.Rect(player_x - 20, player_y, 40, 40)
        for enemy_x in enemies_x:
            enemy_rect = pygame.Rect(enemy_x - 25, enemies_y, 50, 50)
            if player_rect.colliderect(enemy_rect):
                player_speed *= -1
                break
        
        platform_offset = (platform_offset + platform_speed) % WIDTH
        
        # Dibujar fondo
        screen.fill(SKY)
        
        # Dibujar plataformas de fondo
        draw_platforms(screen, platform_offset)
        
        # Dibujar cubo muy feliz a la izquierda (más arriba)
        draw_player_face(screen, player_x, player_y, 40, happiness=100)
        
        # Dibujar enemigos a la derecha (más abajo)
        for i, enemy_x in enumerate(enemies_x):
            if i % 2 == 0:
                draw_enemy(screen, enemy_x, enemies_y, 22, "circle")
            else:
                draw_enemy(screen, enemy_x, enemies_y, 15, "triangle")
        
        # Dibujar título y controles
        title = font.render("Las aventuras de Ruby el Cubo", True, BLUE)
        play = small.render("Presiona ENTER para jugar", True, BLACK)
        exit_text = small.render("ESC para salir", True, BLACK)

        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 80))
        screen.blit(play, (WIDTH // 2 - play.get_width() // 2, 220))
        screen.blit(exit_text, (WIDTH // 2 - exit_text.get_width() // 2, 260))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.mixer.music.stop()
                return False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    # No detener música aquí, sigue en difficulty_menu
                    return True
                if event.key == pygame.K_ESCAPE:
                    pygame.mixer.music.stop()
                    return False

        pygame.display.flip()

def difficulty_menu(screen, clock):
    """Menú de selección de dificultad"""
    # La música del menú ya está sonando, no es necesario reiniciarla
    font = pygame.font.SysFont(None, 60)
    small = pygame.font.SysFont(None, 40)
    
    selected = 1  # 0=Fácil, 1=Normal, 2=Difícil
    
    while True:
        clock.tick(FPS)
        screen.fill(SKY)
        
        # Título
        title = font.render("Selecciona Dificultad", True, BLUE)
        screen.blit(title, (WIDTH // 2 - title.get_width() // 2, 80))
        
        # Opciones
        options = ["Facil (3 vidas)", "Normal (2 vidas)", "Dificil (1 vida)"]
        colors = [BLACK, BLACK, BLACK]
        colors[selected] = RED  # Opción seleccionada en rojo
        
        for i, option in enumerate(options):
            text = small.render(option, True, colors[i])
            y_pos = 200 + i * 60
            x_pos = WIDTH // 2 - text.get_width() // 2
            screen.blit(text, (x_pos, y_pos))
            
            # Indicador de selección
            if i == selected:
                pygame.draw.rect(screen, RED, (x_pos - 20, y_pos, text.get_width() + 40, text.get_height()), 3)
        
        # Instrucciones
        instruction = small.render("Flechas: Arriba/Abajo | ENTER: Seleccionar", True, BLACK)
        screen.blit(instruction, (WIDTH // 2 - instruction.get_width() // 2, 400))
        
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.mixer.music.stop()
                return None
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP:
                    selected = (selected - 1) % 3
                elif event.key == pygame.K_DOWN:
                    selected = (selected + 1) % 3
                elif event.key == pygame.K_RETURN:
                    # Detener música del menú antes de iniciar el nivel
                    pygame.mixer.music.stop()
                    # Retorna las vidas según dificultad
                    lives = [3, 2, 1]  # Fácil, Normal, Difícil
                    return lives[selected]
                elif event.key == pygame.K_ESCAPE:
                    # Volver al menú principal (música sigue sonando)
                    return None
        
        pygame.display.flip()
