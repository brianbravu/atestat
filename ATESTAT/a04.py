""" Vom adauga un ceas (clock)
    ce determina de cate ori pe secunda se executa bucla.
"""

import pygame
pygame.init()

width = 800
height = 600
alb = (255, 255, 255) # Combinatie intre Red, Green si Blue de la 0 la 255
negru = (0, 0, 0)
albastru = (0, 0, 255)
ecran = pygame.display.set_mode((width, height))

clock = pygame.time.Clock()

def main():
    while True: # Bucla principala a jocului
        events = pygame.event.get() # Capteaza evenimentele
        for event in events:
            if event.type == pygame.QUIT:
                return
        ecran.fill(albastru)
        pygame.display.update()

        clock.tick(60)
        
if __name__ == "__main__":
    main()

pygame.quit()
