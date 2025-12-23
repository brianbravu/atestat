""" Vom importa clasa Obiect.
"""

import pygame
from a08 import Object

class Game:
    def __init__(self):
        # Variabilele jocului
        self.width = 800
        self.height = 600      
        self.alb = (255, 255, 255) # Combinatie intre Red, Green si Blue de la 0 la 255
        self.negru = (0, 0, 0)
        self.albastru = (0, 0, 255)
        self.ecran = pygame.display.set_mode((self.width, self.height))
        #Adaugare imagini
        self.fundal = Object(0, 0, self.width, self.height, "imagine_fundal.jpg")
        self.comoara = Object(400, 300, 50, 50, "imagine_comoara.jpg")
        # Adaugare clock
        self.clock = pygame.time.Clock()

    def draw(self):
        # self.ecran.fill(albastru)
        self.ecran.blit(self.fundal.picture,(self.fundal.x, self.fundal.y))
        self.ecran.blit(self.comoara.picture, (self.comoara.x, self.comoara.y))
        pygame.display.update()

    # Bucla principala a jocului
    def main(self):
        while True:
            events = pygame.event.get() # Capteaza evenimentele
            for event in events:
                if event.type == pygame.QUIT:
                    return
            self.draw()
            self.clock.tick(60)

