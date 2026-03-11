import pygame
import random
import os
from src.core.settings import *

class Enemy(pygame.sprite.Sprite):
    def __init__(self, level):
        super().__init__()
        # 1. Cargar imagen aleatoria para el enemigo (puedes usar ship_1 o ship_2)
        path = os.path.join("assets", "images", "ship_4.png") # O la que prefieras para enemigos
        
        try:
            self.image = pygame.image.load(path).convert_alpha()
            # Invertimos la nave para que mire hacia abajo (hacia el jugador)
            self.image = pygame.transform.flip(self.image, False, True)
            self.image = pygame.transform.scale(self.image, (50, 50))
        except:
            self.image = pygame.Surface((40, 40))
            self.image.fill(LASER_R)

        self.rect = self.image.get_rect()
        
        # 2. Posición inicial aleatoria en la parte superior
        self.rect.x = random.randrange(0, SCREEN_WIDTH - self.rect.width)
        self.rect.y = random.randrange(-150, -100) # Aparece fuera de pantalla arriba
        
        # 3. Velocidad basada en el nivel (tomada de settings.py)
        self.speed_y = LEVELS[level]["v_enemigo"]
        self.speed_x = random.randrange(-1, 2) # Movimiento lateral ligero

    def update(self):
        """Movimiento constante hacia abajo con rebote lateral"""
        self.rect.y += self.speed_y
        self.rect.x += self.speed_x 
        
        # --- MEJORA: REBOTE LATERAL ---
        # Si el enemigo toca los bordes laterales, cambia de dirección
        if self.rect.right > SCREEN_WIDTH or self.rect.left < 0:
            self.speed_x *= -1

        # --- REAPARICIÓN ---
        # Si el enemigo sale por abajo (SCREEN_HEIGHT), lo mandamos arriba de nuevo
        if self.rect.top > SCREEN_HEIGHT:
            # Lo ubicamos en una X aleatoria dentro de la pantalla
            self.rect.x = random.randrange(0, SCREEN_WIDTH - self.rect.width)
            # Lo ubicamos arriba de la pantalla para que parezca que viene otro
            self.rect.y = random.randrange(-150, -40)


