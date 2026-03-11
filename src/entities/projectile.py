import pygame
from src.core.settings import *

class Projectile(pygame.sprite.Sprite):
    def __init__(self, x, y, speed_y, color):
        super().__init__()
        # Creamos un láser simple (rectángulo estirado)
        # En el futuro puedes cargar una imagen .png aquí
        self.image = pygame.Surface((4, 20))
        self.image.fill(color)
        self.rect = self.image.get_rect()
        
        # El proyectil aparece justo donde está la nave
        self.rect.centerx = x
        self.rect.bottom = y
        self.speed_y = speed_y # Negativo para ir hacia arriba, positivo para abajo

    def update(self):
        """Mueve el proyectil y lo elimina si sale de la pantalla"""
        self.rect.y += self.speed_y
        
        # Si el láser sale de la galaxia, lo borramos para no consumir memoria
        if self.rect.bottom < 0 or self.rect.top > SCREEN_HEIGHT:
            self.kill()
