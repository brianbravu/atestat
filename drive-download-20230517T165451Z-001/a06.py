""" Vom crea o clasa cu numele Game.
    Aceasta clasa urmeaza a fi folosita in programul principal.
"""

import pygame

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
        fundal = pygame.image.load("imagine_fundal.jpg")
        self.fundal = pygame.transform.scale(fundal, (self.width, self.height))
        comoara = pygame.image.load("imagine_comoara.jpg")
        self.comoara = pygame.transform.scale(comoara, (50, 50))
        # Adaugare clock
        self.clock = pygame.time.Clock()

    def draw(self):
        # self.ecran.fill(albastru)
        self.ecran.blit(self.fundal,(0, 0))
        self.ecran.blit(self.comoara, (400, 300))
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

