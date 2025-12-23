""" Vom crea o clasa generala pentru obiectele jocului.
    Aceasta clasa va fi utilizata in programul principal.
"""

import pygame

class Obiect:
    def __init__(self, x, y, L, l, picture_path):
        picture = pygame.image.load(picture_path)
        self.picture = pygame.transform.scale(picture, (L, l))

        self.x = x
        self.y = y
        self.width = L
        self.height = l
