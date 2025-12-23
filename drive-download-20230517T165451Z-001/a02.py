""" Intrucat fereastra dispare,
    va trebui sa cream o bucla (structura repetitiva).
"""

import pygame
pygame.init()

width = 800
height = 600
alb = (255, 255, 255) # Combinatie intre Red, Green si Blue de la 0 la 255
negru = (0, 0, 0)
ecran = pygame.display.set_mode((width, height))

# Bucla principala a jocului
while True:
    ecran.fill(negru)
    pygame.display.update()

pygame.quit()
