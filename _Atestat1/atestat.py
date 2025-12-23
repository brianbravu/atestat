''' Vom crea un obiect de tipul Game.
    Vom importa clasa Game din modulul game.
'''

import pygame
from game import Game

pygame.init()

joc = Game()
joc.ruleaza()

pygame.quit()
