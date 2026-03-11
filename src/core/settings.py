# src/core/settings.py

# --- CONFIGURACIÓN DE PANTALLA ---
SCREEN_WIDTH = 1000
SCREEN_HEIGHT = 800
FPS = 60
TITLE = "VANGUARDIA ESTELAR: EPISODIO I"


# --- COLORES IMPACTANTES (NEON GALÁCTICO) ---
BLACK   = (5, 5, 15)        # Negro azulado profundo (espacio)
WHITE   = (250, 250, 250)   # Estrellas y texto
LASER_G = (0, 255, 127)     # Verde Esmeralda (Aliados)
LASER_R = (255, 20, 60)      # Rojo Eléctrico (Imperio)
CYAN    = (0, 238, 255)     # Escudos / UI
GOLD    = (255, 215, 0)     # Explosiones / Items especiales

# --- LÓGICA DE NIVELES ---
# Cada nivel define cuántos enemigos hay y qué tan rápido se mueven
MAX_LEVEL = 5
LEVELS = {
    1: {
        "nombre": "Cinturón de Asteroides",
        "enemigos": 8,
        "v_enemigo": 3,
        "color_ambiente": (10, 10, 30)
    },
    2: {
        "nombre": "Nebulosa Roja",
        "enemigos": 12,
        "v_enemigo": 4,
        "color_ambiente": (30, 5, 5)
    },
    3: {
        "nombre": "Asedio Estelar",
        "enemigos": 18,
        "v_enemigo": 5,
        "color_ambiente": (5, 30, 5)
    },
    4: {
        "nombre": "Flota Imperial",
        "enemigos": 25,
        "v_enemigo": 7,
        "color_ambiente": (25, 25, 10)
    },
    5: {
        "nombre": "Base de la Estrella Oscura",
        "enemigos": 35,
        "v_enemigo": 9,
        "color_ambiente": (40, 0, 0)
    }
}

# Añade esto al final de settings.py
SHIP_IMAGES = [
    "ship_0.png", # Nivel 1
    "ship_1.png", # Nivel 2
    "ship_2.png", # Nivel 3
    "ship_3.png", # Nivel 4
    "ship_4.png"  # Nivel 5 (Nave Definitiva)
]

# Colores para el menú de selección
GRAY = (100, 100, 100)

# --- SISTEMA DE PUNTUACIÓN ---
PUNTOS_POR_ENEMIGO = 100
COLOR_SCORE = (255, 255, 0)  # Amarillo brillante para que resalte

# --- SISTEMA DE SALUD ---
PLAYER_HEALTH_MAX = 100
ENEMY_DAMAGE = 20  # Te quita vida si te toca
BAR_WIDTH = 200
BAR_HEIGHT = 15

# --- CONFIGURACIÓN DE ESTRELLAS ---
NUM_STARS = 100
STAR_COLOR = (200, 200, 200) # Gris claro/blanco para que no distraiga

