""" Vom importa clasa Obiect.
"""

import pygame
from obiect import Obiect
from jucator import Jucator

class Game:
    def __init__(self): # Metoda constructor
        # Variabilele jocului
        self.width = 800
        self.height = 600      
        self.alb = (255, 255, 255) # Combinatie intre Red, Green si Blue de la 0 la 255
        self.negru = (0, 0, 0)
        self.albastru = (0, 0, 255)
        self.ecran = pygame.display.set_mode((self.width, self.height))

        #Adaugare imagini
        self.fundal = Obiect(0, 0, self.width, self.height, "imagine_fundal.jpg")
        self.comoara = Obiect(400, 300, 50, 50, "imagine_comoara.jpg")

        # Adaugare clock
        self.clock = pygame.time.Clock()

        # Adaugare jucatori
        self.jucator1 = Jucator(325, 50, 50, 50, "player.png", 10)
        self.jucator2 = Jucator(375, 50, 50, 50, "spaceship.png", 20)

    def draw(self):
        # self.ecran.fill(albastru)
        self.ecran.blit(self.fundal.picture,(self.fundal.x, self.fundal.y))
        self.ecran.blit(self.comoara.picture, (self.comoara.x, self.comoara.y))
        self.ecran.blit(self.jucator1.picture,(self.jucator1.x, self.jucator1.y))
        self.ecran.blit(self.jucator2.picture,(self.jucator2.x, self.jucator2.y))
        pygame.display.update()

    # Bucla principala a jocului
    def main(self):
        while True:
            events = pygame.event.get() # Capteaza evenimentele
            for event in events:
                if event.type == pygame.QUIT:
                    return
                elif event.type == pygame.KEYDOWN: # Am apasat tastatura
                    if event.key == pygame.K_LEFT: # Sageata din stanga
                        pass
                    elif event.key == pygame.K_UP: # Sageata de sus
                        pass
                    elif event.key == pygame.K_RIGHT: # Sageata din dreapta
                        pass
                    elif event.key == pygame.K_DOWN: # Sageata de jos
                        pass
                elif event.type == pygame.KEYUP: # Am ridicat degetul de pe tastatura
                    if event.key == pygame.K_LEFT or event.key == pygame.K_UP or event.key == pygame.K_RIGHT or event.key == pygame.K_DOWN:
                        pass
            self.jucator1.move(1, 1, self.width - 10, self.height - 10)
            self.draw()
            self.clock.tick(60)

