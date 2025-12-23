""" Vom adauga imagini pe fereastra.
    Imaginile se 'arunca' pe ecran cu comanda blit.
"""

import pygame
pygame.init()

# Variabilele jocului
width = 800
height = 600
alb = (255, 255, 255) # Combinatie intre Red, Green si Blue de la 0 la 255
negru = (0, 0, 0)
albastru = (0, 0, 255)
ecran = pygame.display.set_mode((width, height))

#Adaugare imagini
fundal = pygame.image.load("imagine_fundal.jpg")
fundal = pygame.transform.scale(fundal, (width, height))
comoara = pygame.image.load("imagine_comoara.jpg")
comoara = pygame.transform.scale(comoara, (50, 50))

# Adaugare clock
clock = pygame.time.Clock()

# Bucla principala a jocului
def main():
    while True:
        events = pygame.event.get() # Capteaza evenimentele
        for event in events:
            if event.type == pygame.QUIT:
                return
        ecran.blit(fundal,(0, 0))
        ecran.blit(comoara, (400, 300))
        pygame.display.update()

        clock.tick(60)
        
if __name__ == "__main__":
    main()

pygame.quit()
