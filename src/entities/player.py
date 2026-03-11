import pygame
import os
from src.core.settings import *
from .projectile import Projectile

import pygame
import os
from src.core.settings import *
from .projectile import Projectile

class Player(pygame.sprite.Sprite):
    # CORRECCIÓN: Cambiamos 'level' por 'ship_index' para que coincida con game.py
    def __init__(self, ship_index=0): 
        super().__init__()
        
        self.ship_index = ship_index
        self.health = PLAYER_HEALTH_MAX
        self.speed = 7
        
        # Cargamos la imagen inicial
        self.load_ship_image()

    def load_ship_image(self):
        """Busca la imagen ship_X.png basada en el índice actual"""
        image_name = f"ship_{self.ship_index}.png"
        path = os.path.join("assets", "images", image_name)
        
        try:
            self.image = pygame.image.load(path).convert_alpha()
            self.image = pygame.transform.scale(self.image, (90, 90))
        except pygame.error:
            # Si no encuentra la imagen, crea un cuadrado cian de emergencia
            print(f"Error: No se pudo cargar {image_name}")
            self.image = pygame.Surface((60, 60))
            self.image.fill(CYAN)

        # Si ya existía un rect, guardamos su centro para que la nave no salte
        if hasattr(self, 'rect'):
            old_center = self.rect.center
            self.rect = self.image.get_rect()
            self.rect.center = old_center
        else:
            self.rect = self.image.get_rect()
            self.rect.centerx = SCREEN_WIDTH // 2
            self.rect.bottom = SCREEN_HEIGHT - 20

    def shoot(self):
        """Crea un proyectil desde la punta de la nave"""
        return Projectile(self.rect.centerx, self.rect.top, -12, LASER_G)

    def update(self):
        """Manejo del movimiento con límites de pantalla"""
        keys = pygame.key.get_pressed()
        if (keys[pygame.K_LEFT] or keys[pygame.K_a]) and self.rect.left > 0:
            self.rect.x -= self.speed
        if (keys[pygame.K_RIGHT] or keys[pygame.K_d]) and self.rect.right < SCREEN_WIDTH:
            self.rect.x += self.speed
        if (keys[pygame.K_UP] or keys[pygame.K_w]) and self.rect.top > 0:
            self.rect.y -= self.speed
        if (keys[pygame.K_DOWN] or keys[pygame.K_s]) and self.rect.bottom < SCREEN_HEIGHT:
            self.rect.y += self.speed

    # Dentro de la clase Player:
    def shoot(self):
        # El láser sale del centro de la nave hacia arriba (velocidad -10)
        return Projectile(self.rect.centerx, self.rect.top, -10, LASER_G)
