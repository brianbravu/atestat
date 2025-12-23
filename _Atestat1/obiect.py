''' In joc vom folosi mai multe obiecte:
    jucatori, inamici, miscari etc.
'''

import pygame

#definim o clasa pentru entitati grafice
class Obiect:

    def __init__(self,x,y,L,l,cale_picture):
        picture = pygame.image.load(cale_picture)
        self.picture = pygame.transform.scale(picture,(L,l))

        self.x = x
        self.y = y
        self.width = L
        self.height = l
