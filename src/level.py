import pygame
import os
from src.settings import *
from src.entities.player import Player
from src.entities.platform import Platform
from src.entities.enemy import Enemy
from src.entities.fast_enemy import FastEnemy

def run_level(screen, clock, lives=1):
    # Cargar y reproducir música del nivel
    music_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'assets', 'sounds', 'Mnivel.mp3')
    if os.path.exists(music_path):
        pygame.mixer.music.load(music_path)
        pygame.mixer.music.play(-1)  # -1 = loop infinito
    
    player = Player(50, 300)
    score = 0
    enemies_killed = 0  # Contador de enemigos muertos
    current_lives = lives
    font = pygame.font.Font(None, 36)
    large_font = pygame.font.Font(None, 72)
    warning_font = pygame.font.Font(None, 60)
    
    # Cámara
    camera_x = 0
    
    # Control de advertencia
    warning_shown = False
    show_warning_timer = 0

    platforms = pygame.sprite.Group()
    enemies = pygame.sprite.Group()
    fast_enemies = pygame.sprite.Group()

    platforms.add(
        # Plataforma base (suelo) - con hueco para dificultad
        Platform(0, 450, 850, 50, is_ground=True),  # Suelo izquierdo
        Platform(950, 450, 850, 50, is_ground=True),  # Suelo derecho
        
        # Primera sección de saltos
        Platform(100, 380, 110, 20),
        Platform(250, 340, 110, 20),
        Platform(400, 300, 110, 20),
        Platform(550, 340, 110, 20),
        Platform(700, 380, 110, 20),
        
        # Segunda sección - saltos más altos
        Platform(300, 240, 100, 20),
        Platform(600, 240, 100, 20),
        
        # Tercera sección - desafío
        Platform(350, 120, 90, 20),
        Platform(650, 120, 90, 20),
        
        # Cuarta sección
        Platform(900, 380, 110, 20),
        Platform(1100, 300, 110, 20),
        Platform(1300, 380, 110, 20),
        
        # Quinta sección
        Platform(1000, 240, 100, 20),
        Platform(1200, 240, 100, 20),
        
        # Sexta sección
        Platform(1100, 120, 90, 20),
        Platform(1400, 120, 90, 20),
        
        # Plataforma de victoria
        Platform(1500, 70, 300, 20)
    )

    enemies.add(
        # Enemies en la sección base
        Enemy(300, 415),
        Enemy(550, 415),
        Enemy(700, 415),
        
        # Enemies en la segunda sección
        Enemy(250, 310),
        Enemy(600, 310),
        
        # Enemies en la tercera sección
        Enemy(400, 180),
        Enemy(700, 180),
        
        # Enemies en la cuarta sección
        Enemy(950, 350),
        Enemy(1250, 350),
        
        # Enemies en la quinta sección
        Enemy(1050, 270),
        Enemy(1350, 270)
    )

    all_sprites = pygame.sprite.Group(player, platforms, enemies)

    running = True
    while running:
        clock.tick(FPS)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.mixer.music.stop()
                running = False

        enemies.update()
        fast_enemies.update()
        player.update(platforms)
        
        # Actualizar cámara para seguir al jugador
        camera_x = player.rect.centerx - WIDTH // 3
        camera_x = max(0, min(camera_x, WORLD_WIDTH - WIDTH))

        # Detectar colisiones con enemigos normales
        for enemy in enemies:
            if enemy.alive:
                if (player.rect.colliderect(enemy.rect) and 
                    player.vel_y > 0 and 
                    player.rect.bottom <= enemy.rect.top + 10):
                    enemy.kill_enemy()
                    enemies_killed += 1
                    # Primeros 4 enemigos dan 6 puntos, siguientes 4 dan 10 puntos
                    if enemies_killed <= 4:
                        score += 6
                    else:
                        score += 10
                    player.vel_y = -10
                elif player.rect.colliderect(enemy.rect) and not player.invulnerable:
                    current_lives -= 1
                    if current_lives <= 0:
                        pygame.mixer.music.stop()
                        running = False
                    else:
                        # Reiniciar posición del jugador
                        player.rect.x = 50
                        player.rect.y = 300
                        player.vel_y = 0
                        # Activar invulnerabilidad
                        player.activate_invulnerability(120)
                        # Pequeña pausa visual
                        pygame.time.wait(500)
        
        # Detectar colisiones con enemigos rápidos
        for fast_enemy in fast_enemies:
            if fast_enemy.alive:
                if (player.rect.colliderect(fast_enemy.rect) and 
                    player.vel_y > 0 and 
                    player.rect.bottom <= fast_enemy.rect.top + 10):
                    fast_enemy.kill_enemy()
                    enemies_killed += 1
                    # Primeros 4 enemigos dan 6 puntos, siguientes 4 dan 10 puntos
                    if enemies_killed <= 4:
                        score += 6
                    else:
                        score += 10
                    player.vel_y = -10
                elif player.rect.colliderect(fast_enemy.rect) and not player.invulnerable:
                    current_lives -= 1
                    if current_lives <= 0:
                        pygame.mixer.music.stop()
                        running = False
                    else:
                        # Reiniciar posición del jugador
                        player.rect.x = 50
                        player.rect.y = 300
                        player.vel_y = 0
                        # Activar invulnerabilidad
                        player.activate_invulnerability(120)
                        # Pequeña pausa visual
                        pygame.time.wait(500)
        
        # Mostrar advertencia cuando falten 2 kills (después de 6 enemigos muertos = 44 puntos)
        if score >= 44 and not warning_shown:
            warning_shown = True
            show_warning_timer = 90  # 1.5 segundos
        
        # Agregar enemigos rápidos después de mostrar advertencia
        if score >= 44 and len(fast_enemies) == 0 and show_warning_timer == 0:
            fast_enemies.add(
                FastEnemy(400, 300),
                FastEnemy(700, 250),
                FastEnemy(900, 300),
                FastEnemy(600, 200)
            )
        
        # Decrementar timer de advertencia
        if show_warning_timer > 0:
            show_warning_timer -= 1
        
        # Victoria al alcanzar 64 puntos (4 al cubo = 64)
        if score >= 64:
            # Cinematica de victoria con 3 cubos amigos
            screen.fill(SKY)
            
            # Cubo principal (rojo) - centro
            main_cube_x = WIDTH // 2
            main_cube_y = HEIGHT // 2 - 40
            pygame.draw.rect(screen, RED, (main_cube_x - 25, main_cube_y - 25, 50, 50))
            pygame.draw.circle(screen, BLACK, (main_cube_x - 12, main_cube_y - 12), 3)
            pygame.draw.circle(screen, BLACK, (main_cube_x + 12, main_cube_y - 12), 3)
            pygame.draw.arc(screen, BLACK, (main_cube_x - 10, main_cube_y + 5, 20, 16), 3.14, 6.28, 3)
            
            # Animación de llegada de los otros 2 cubos (verde y azul)
            for frame in range(90):  # 1.5 segundos
                screen.fill(SKY)
                
                # Cubo principal (rojo) - centro
                pygame.draw.rect(screen, RED, (main_cube_x - 25, main_cube_y - 25, 50, 50))
                pygame.draw.circle(screen, BLACK, (main_cube_x - 12, main_cube_y - 12), 3)
                pygame.draw.circle(screen, BLACK, (main_cube_x + 12, main_cube_y - 12), 3)
                pygame.draw.arc(screen, BLACK, (main_cube_x - 10, main_cube_y + 5, 20, 16), 3.14, 6.28, 3)
                
                # Cubo verde - izquierda (entra desde fuera)
                left_cube_x = main_cube_x - 100 + (frame * 100 // 90)
                if left_cube_x > main_cube_x - 80:
                    pygame.draw.rect(screen, GREEN, (left_cube_x - 20, main_cube_y - 20, 40, 40))
                    pygame.draw.circle(screen, BLACK, (left_cube_x - 10, main_cube_y - 10), 2)
                    pygame.draw.circle(screen, BLACK, (left_cube_x + 10, main_cube_y - 10), 2)
                    pygame.draw.arc(screen, BLACK, (left_cube_x - 8, main_cube_y + 5, 16, 12), 3.14, 6.28, 2)
                
                # Cubo azul - derecha (entra desde fuera)
                right_cube_x = main_cube_x + 100 - (frame * 100 // 90)
                if right_cube_x < main_cube_x + 80:
                    pygame.draw.rect(screen, BLUE, (right_cube_x - 20, main_cube_y - 20, 40, 40))
                    pygame.draw.circle(screen, BLACK, (right_cube_x - 10, main_cube_y - 10), 2)
                    pygame.draw.circle(screen, BLACK, (right_cube_x + 10, main_cube_y - 10), 2)
                    pygame.draw.arc(screen, BLACK, (right_cube_x - 8, main_cube_y + 5, 16, 12), 3.14, 6.28, 2)
                
                pygame.display.flip()
                clock.tick(FPS)
            
            # Pantalla final con los 3 cubos juntos
            screen.fill(SKY)
            
            # Cubo principal (rojo) - centro
            pygame.draw.rect(screen, RED, (main_cube_x - 25, main_cube_y - 25, 50, 50))
            pygame.draw.circle(screen, BLACK, (main_cube_x - 12, main_cube_y - 12), 3)
            pygame.draw.circle(screen, BLACK, (main_cube_x + 12, main_cube_y - 12), 3)
            pygame.draw.arc(screen, BLACK, (main_cube_x - 10, main_cube_y + 5, 20, 16), 3.14, 6.28, 3)
            
            # Cubo verde - izquierda
            left_cube_x = main_cube_x - 80
            pygame.draw.rect(screen, GREEN, (left_cube_x - 20, main_cube_y - 20, 40, 40))
            pygame.draw.circle(screen, BLACK, (left_cube_x - 10, main_cube_y - 10), 2)
            pygame.draw.circle(screen, BLACK, (left_cube_x + 10, main_cube_y - 10), 2)
            pygame.draw.arc(screen, BLACK, (left_cube_x - 8, main_cube_y + 5, 16, 12), 3.14, 6.28, 2)
            
            # Cubo azul - derecha
            right_cube_x = main_cube_x + 80
            pygame.draw.rect(screen, BLUE, (right_cube_x - 20, main_cube_y - 20, 40, 40))
            pygame.draw.circle(screen, BLACK, (right_cube_x - 10, main_cube_y - 10), 2)
            pygame.draw.circle(screen, BLACK, (right_cube_x + 10, main_cube_y - 10), 2)
            pygame.draw.arc(screen, BLACK, (right_cube_x - 8, main_cube_y + 5, 16, 12), 3.14, 6.28, 2)
            
            # Texto de victoria
            victory_text = large_font.render("Felicidades", True, BLACK)
            subtitle = font.render("4 al cubo = 64!", True, BLUE)
            text_rect = victory_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 120))
            subtitle_rect = subtitle.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 170))
            screen.blit(victory_text, text_rect)
            screen.blit(subtitle, subtitle_rect)
            
            pygame.display.flip()
            pygame.time.wait(2500)
            pygame.mixer.music.stop()
            return
        
        # Game over si cae al vacío (muy abajo)
        if player.rect.top > HEIGHT and not player.invulnerable:
            current_lives -= 1
            if current_lives <= 0:
                pygame.mixer.music.stop()
                running = False
            else:
                # Reiniciar posición del jugador
                player.rect.x = 50
                player.rect.y = 300
                player.vel_y = 0
                player.activate_invulnerability(120)
                pygame.time.wait(500)

        screen.fill(SKY)
        
        # Dibujar plataformas con desplazamiento de cámara
        for platform in platforms:
            screen_rect = platform.rect.copy()
            screen_rect.x -= camera_x
            pygame.draw.rect(screen, GREEN, screen_rect)
        
        # Dibujar jugador
        player_rect = player.rect.copy()
        player_rect.x -= camera_x
        screen.blit(player.image, player_rect)
        
        # Dibujar boca del jugador según score (5 estados) - 4 al cubo = 64
        mouth_x = player_rect.centerx
        mouth_y = player_rect.centery + 8
        
        if score < 13:
            # Estado 1: Muy triste (arco grande hacia abajo)
            pygame.draw.arc(screen, BLACK, (mouth_x - 8, mouth_y - 2, 16, 10), 0, 3.14, 3)
        elif score < 26:
            # Estado 2: Triste (arco pequeño hacia abajo)
            pygame.draw.arc(screen, BLACK, (mouth_x - 6, mouth_y - 1, 12, 6), 0, 3.14, 2)
        elif score < 39:
            # Estado 3: Neutral (línea recta)
            pygame.draw.line(screen, BLACK, (mouth_x - 8, mouth_y), (mouth_x + 8, mouth_y), 2)
        elif score < 52:
            # Estado 4: Feliz (arco hacia arriba)
            pygame.draw.arc(screen, BLACK, (mouth_x - 8, mouth_y - 6, 16, 12), 3.14, 6.28, 2)
        else:
            # Estado 5: Muy feliz (arco grande hacia arriba)
            pygame.draw.arc(screen, BLACK, (mouth_x - 10, mouth_y - 8, 20, 16), 3.14, 6.28, 3)
        
        # Dibujar enemigos normales
        for enemy in enemies:
            if enemy.alive:
                enemy_rect = enemy.rect.copy()
                enemy_rect.x -= camera_x
                screen.blit(enemy.image, enemy_rect)
        
        # Dibujar enemigos rápidos
        for fast_enemy in fast_enemies:
            if fast_enemy.alive:
                fast_rect = fast_enemy.rect.copy()
                fast_rect.x -= camera_x
                screen.blit(fast_enemy.image, fast_rect)
        
        # Mostrar puntuación
        score_text = font.render(f"Puntuacion: {score}", True, BLACK)
        screen.blit(score_text, (10, 10))
        
        # Mostrar vidas como mini cubos
        for i in range(current_lives):
            mini_cube_x = 220 + i * 30
            mini_cube_y = 15
            # Mini cubo rojo
            pygame.draw.rect(screen, RED, (mini_cube_x, mini_cube_y, 20, 20))
            # Ojos del mini cubo
            pygame.draw.circle(screen, BLACK, (mini_cube_x + 7, mini_cube_y + 8), 2)
            pygame.draw.circle(screen, BLACK, (mini_cube_x + 13, mini_cube_y + 8), 2)
            # Boca feliz del mini cubo
            pygame.draw.arc(screen, BLACK, (mini_cube_x + 5, mini_cube_y + 10, 10, 8), 3.14, 6.28, 1)
        
        # Mostrar advertencia si está activa
        if show_warning_timer > 0:
            warning_text = warning_font.render("Cuidado!!", True, RED)
            text_rect = warning_text.get_rect(center=(WIDTH // 2, HEIGHT // 2))
            # Fondo semi-transparente
            overlay = pygame.Surface((warning_text.get_width() + 40, warning_text.get_height() + 20))
            overlay.fill(YELLOW)
            overlay.set_alpha(200)
            screen.blit(overlay, (text_rect.x - 20, text_rect.y - 10))
            screen.blit(warning_text, text_rect)
        
        pygame.display.flip()
