# main.py
import pygame
import sys
from src.core.game import Game  # Esto conecta la raíz con tu carpeta src

def main():
    game = Game()
    game.run()

if __name__ == "__main__":
    main()
