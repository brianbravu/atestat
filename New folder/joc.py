"""
    Vom crea un obiect (variabila) de tip Game.
    Vom importa clasa Game.
"""

import pygame
from game import Game

pygame.init()

joc=Game()

if __name__ == "__main__":
    joc.main()

pygame.quit()

