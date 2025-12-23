""" Vom crea un eveniment pentru oprirea jocului.
    Orice joc trebuie sa aiba un asemenea eveniment.
"""

import pygame
pygame.init()

width = 800
height = 600
alb = (255, 255, 255) # Combinatie intre Red, Green si Blue de la 0 la 255
negru = (0, 0, 0)
ecran = pygame.display.set_mode((width, height))

def main():
    while True: # Bucla principala a jocului
        events = pygame.event.get() # Capteaza evenimentele
        for event in events:
            if event.type == pygame.QUIT:
                return
        ecran.fill(alb)
        pygame.display.update()

if __name__ == "__main__":
    main()

pygame.quit()
