# Las Aventuras de Ruby el Cubo

## Introducción

Las Aventuras de Ruby el Cubo es un juego de plataformas 2D donde encarnas a Ruby, un valiente cubito rojo que debe saltar, esquivar y derrotar enemigos para rescatar a sus amigos que han sido capturados por misteriosos enemigos círculos y triángulos.

El juego presenta un desafiante sistema de plataformas con enemigos cada vez más peligrosos, un innovador sistema de dificultades y una emocionante cinemática de victoria.

---

## Historia

Ruby es un pequeño cubo rojo lleno de coraje que vive felizmente con sus dos amigos: un cubo verde y un cubo azul. Un día, unos enemigos malvados (círculos azules y triángulos rojos) capturan a sus amigos y los encierran en lo profundo del mundo plataformero.

**Tu misión:** Ayuda a Ruby a derrotar a **8 enemigos** para liberar a sus amigos y reunirse con ellos en una celebración épica.

---

## Controles

| Tecla          | Acción                      |
| -------------- | --------------------------- |
| **A**          | Movimiento a la izquierda   |
| **D**          | Movimiento a la derecha     |
| **ESPACIO**    | Saltar                      |
| **LCTRL**      | Agacharse                   |
| **S**          | Bajar de plataformas aéreas |
| **ENTER**      | Seleccionar en menúes       |
| **ESC**        | Salir / Volver al menú      |
| **Flechas ↑↓** | Navegar en menús            |

---

## Mecánicas del Juego

### Movimiento y Físicas

- Ruby puede moverse suavemente en dos direcciones
- El salto tiene una altura controlada y realista
- Existe un límite de velocidad de caída
- Las plataformas pueden ser atravesadas presionando "S" para bajar

### Sistema de Vidas

El juego ofrece tres dificultades:

- **Fácil:** 3 vidas
- **Normal:** 2 vidas
- **Difícil:** 1 vida

Cuando pierdes una vida, reapareces con **2 segundos de invulnerabilidad**

### Enemigos

**Enemigos Círculos (Azules):**

- Aparecen al inicio del nivel
- Se mueven horizontalmente
- Velocidad lenta y predecible

**Enemigos Triángulos (Rojo-Naranja):**

- Aparecen cuando acumulas 44 puntos
- Se mueven en 4 direcciones: arriba, abajo, izquierda, derecha
- Movimiento aleatorio más impredecible
- Más rápidos que los círculos

### Sistema de Puntuación

El juego utiliza un elegante sistema matemático: **4 al cubo = 64**

- **Primeros 4 enemigos:** 6 puntos cada uno = 24 puntos
- **Siguientes 4 enemigos:** 10 puntos cada uno = 40 puntos
- **Total:** 24 + 40 = **64 puntos** para ganar

### Cara Expresiva de Ruby

La cara de Ruby cambia según tu progreso:

- **0-13 pts:** Muy triste
- **13-26 pts:** Triste
- **26-39 pts:** Neutral
- **39-52 pts:** Feliz
- **52-64 pts:** Muy feliz

### Sistema de Audio

El juego incluye música de fondo inmersiva:

- **Menús (Mmenu.mp3):** Música que se reproduce continuamente en el menú principal y el menú de selección de dificultad
- **Nivel (Mnivel.mp3):** Música que acompaña toda la experiencia de juego
- **Transiciones Automáticas:** La música cambia suavemente al pasar del menú al nivel y viceversa
- **Control Inteligente:** La música se detiene automáticamente al ganar, perder o salir del juego

---

## Dependencias

### Requerimientos

- **Python 3.7+**
- **Pygame 2.0+**

### Instalación de Dependencias

```bash
pip install pygame
```

O usar el archivo requirements.txt:

```bash
pip install -r requirements.txt
```

### Versiones Probadas

- Python 3.8, 3.9, 3.10, 3.11
- Pygame 2.0.0 y superiores

---

## Cómo Ejecutar el Juego

1. Asegúrate de tener Python instalado
2. Instala pygame: `pip install pygame`
3. Navega a la carpeta del proyecto
4. Ejecuta el juego:

```bash
# Opción 1 (recomendada)
python main.py

# Opción 2
python -m src.main
```

---

## Cómo se Hizo el Juego

### Arquitectura del Proyecto

```
KodLand_PruebaTecnica/
├── src/                          # Código fuente principal
│   ├── main.py                   # Punto de entrada del juego
│   ├── settings.py               # Configuración global
│   ├── menu.py                   # Sistema de menús
│   ├── level.py                  # Lógica principal del nivel
│   ├── __init__.py               # Paquete de Python
│   └── entities/                 # Clases de entidades del juego
│       ├── __init__.py           # Paquete de Python
│       ├── player.py             # Clase del jugador
│       ├── platform.py           # Clase de plataformas
│       ├── enemy.py              # Clase de enemigos círculos
│       └── fast_enemy.py         # Clase de enemigos triángulos
├── assets/                       # Recursos del juego (futuros)
│   ├── images/                   # Imágenes y sprites
│   ├── sounds/                   # Archivos de audio
│   └── fonts/                    # Fuentes de texto
├── main.py                       # Punto de entrada (wrapper)
├── README.md                     # Este archivo
├── requirements.txt              # Dependencias del proyecto
└── .gitignore                    # Archivos ignorados por git
```

### Estructura de Código

**main.py:**

- Gestiona el flujo general del juego
- Controla transiciones entre menú → dificultad → nivel

**menu.py:**

- Menú principal interactivo con animaciones
- Menú de dificultad con selección de tres niveles
- Cubo animado huyendo de enemigos en el fondo

**level.py:**

- Lógica principal del juego
- Sistema de cámara que sigue al jugador
- Manejo de colisiones y puntuación
- Cinemática de victoria con 3 cubos

**player.py:**

- Movimiento con física realista
- Sistema de gravedad
- Manejo de saltos y agacharse
- Sistema de invulnerabilidad con efecto visual

**platform.py:**

- Plataformas con distintos tipos (normales y suelo)
- Sistema para atravesar plataformas aéreas

**enemy.py:**

- Enemigos círculos
- Movimiento horizontal
- Detección de colisiones

**fast_enemy.py:**

- Enemigos triángulos
- Movimiento en 4 direcciones
- Cambio aleatorio de dirección

### Características Técnicas

**Sistema de Cámara:** Sigue al jugador manteniendo vista dinámica
**Física Realista:** Gravedad, velocidad máxima de caída, saltos naturales
**Detección de Colisiones:** AABB para plataformas y enemigos
**Sistema de Vidas:** Con reinicio de posición y período de inmunidad
**Efecto Visual:** Parpadeo durante invulnerabilidad
**Sistema de Dificultad:** 3 niveles seleccionables
**Cinemática:** Animación de victoria con múltiples personajes
**Interfaz Interactiva:** Menús con navegación y selección
**Sistema de Audio:** Música de fondo continua para menús y nivel con transiciones automáticas

### Tecnologías Utilizadas

- **Pygame:** Librería de gráficos 2D y reproducción de audio
- **Python:** Lenguaje de programación
- **Algoritmos de Colisión:** AABB (Axis-Aligned Bounding Box)
- **Sistema de Eventos:** Event-driven para entrada del usuario
- **Pygame.mixer:** Sistema de reproducción de audio para música de fondo

---

## Diseño Visual

- **Colores:** Paleta simple y clara (rojo, azul, verde, amarillo)
- **Perspectiva:** Vista lateral (2D Side-Scroll)
- **Resolución:** 900x500 píxeles
- **Plataformas:** 20 plataformas distribuidas en dificultad progresiva
- **Hueco en el Suelo:** Elemento de riesgo para mayor dificultad

---

## Objetivos de Juego

| Objetivo                | Descripción                                                              |
| ----------------------- | ------------------------------------------------------------------------ |
| **Ganar**               | Derrotar 8 enemigos (acumular 64 puntos) y ver la cinemática de victoria |
| **Perder**              | Quedarse sin vidas o caer al vacío                                       |
| **Desbloquear Desafío** | A los 44 puntos aparecen enemigos triángulos más rápidos                 |

---

## Conocidos / Limitaciones

- Optimizado para resolución 900x500 (se puede adaptar en settings.py)
- El nivel actual es lineal (todos los enemigos deben ser derrotados en el mismo recorrido)
- La IA de enemigos es simple (triángulos con movimiento aleatorio)

---

## Créditos

Desarrollado como parte de la **Prueba Técnica de KodLand** por **Sebastian Herrera**

Inspirado en clásicos juegos de plataformas 2D.

---

**¡Que disfrutes Las Aventuras de Ruby el Cubo! 🎮✨**
