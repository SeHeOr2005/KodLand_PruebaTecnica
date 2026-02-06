# Registro de Cambios

Todos los cambios notables de este proyecto serán documentados en este archivo.

---

## [1.1.0] - 2026-02-05

### Añadido

#### Sistema de Audio

- **Música de fondo para menús**: Archivo `Mmenu.mp3` que se reproduce en loop durante el menú principal y el menú de selección de dificultad
- **Música de fondo para nivel**: Archivo `Mnivel.mp3` que se reproduce en loop durante todo el gameplay
- Transiciones suaves de música entre menú y nivel
- La música se detiene automáticamente al:
  - Ganar el juego (victoria)
  - Perder todas las vidas (game over)
  - Salir del juego (ESC)

---

## [1.0.0] - 2024

### Añadido

#### Funcionalidades Principales

- Sistema de menú principal con animaciones de cubos
- Menú de selección de dificultad (Fácil, Normal, Difícil)
- Sistema de vidas según dificultad seleccionada:
  - Fácil: 3 vidas
  - Normal: 2 vidas
  - Difícil: 1 vida
- Sistema de puntuación simétrico (4³ = 64 puntos para ganar)
- Sistema de 8 enemigos totales:
  - 6 enemigos círculos azules (velocidad normal)
  - 4 enemigos triángulos rojos (velocidad rápida, aparecen a los 44 pts)
- Sistema de cámara que sigue al jugador
- Cinemática de victoria con 3 cubos (Ruby + 2 amigos)

#### Jugabilidad

- Controles de movimiento (A/D)
- Sistema de salto (ESPACIO)
- Agacharse (LCTRL)
- Bajar de plataformas aéreas (S)
- Física realista con gravedad y límite de velocidad de caída
- Sistema de invulnerabilidad temporal después de recibir daño
- Efecto visual de parpadeo durante invulnerabilidad

#### Diseño de Nivel

- 20 plataformas distribuidas con dificultad progresiva
- Hueco en el suelo como elemento de desafío
- Mundo de 1800 píxeles de ancho

#### Sistema de Expresiones

- 5 estados faciales de Ruby según progreso:
  - Muy triste (0-13 pts)
  - Triste (13-26 pts)
  - Neutral (26-39 pts)
  - Feliz (39-52 pts)
  - Muy feliz (52-64 pts)

#### Enemigos

- **Enemigos Círculos**: Movimiento horizontal simple y predecible
- **Enemigos Triángulos**: Movimiento aleatorio en 4 direcciones (arriba, abajo, izquierda, derecha)

#### Documentación

- README completo en español con:
  - Historia del juego
  - Controles
  - Mecánicas del juego
  - Sistema de puntuación
  - Arquitectura del proyecto
  - Instrucciones de instalación
  - Créditos
- Archivo requirements.txt para facilitar instalación
- .gitignore para control de versiones
- Estructura de carpetas profesional

### Organización del Código

- Arquitectura modular con separación de responsabilidades
- Estructura de paquetes:
  - `src/`: Código fuente principal
  - `src/entities/`: Clases de entidades del juego
  - `assets/`: Recursos futuros (imágenes, sonidos, fuentes)
- Archivos `__init__.py` para importaciones correctas

### Técnico

- Sistema de colisión AABB
- Gestión de eventos event-driven
- Optimización de renderizado
- FPS estable a 60

---

## Próximas Funcionalidades (Propuestas)

### Sistema de Audio

- Música de fondo para menú principal
- Música diferente para nivel
- Efectos de sonido:
  - Salto
  - Daño recibido
  - Muerte de enemigo
  - Victoria

### Mejoras Visuales

- Sprites animados para Ruby
- Sprites para enemigos
- Fondos parallax
- Partículas al eliminar enemigos

### Gameplay

- Más niveles con diferentes diseños
- Power-ups temporales
- Sistema de combo para puntuación extra
- Tabla de puntuaciones máximas

### Sistema de Guardado

- Guardar progreso
- Estadísticas de juego
- Desbloqueo de logros

---

**Desarrollado por:** Sebastian Herrera  
**Proyecto:** Prueba Técnica KodLand
