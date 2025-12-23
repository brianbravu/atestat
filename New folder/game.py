""" 
    Vom importa clasa Obiect.
"""

import pygame
from pygame import mixer
from obiect import Obiect
from jucator import Jucator


class Game:  # Se creeaza feresatra principala a jocului.
    def __init__(self):  # Metoda constructor
        # Variabilele jocului
        self.W = 800
        self.H = 600
        self.alb = (255, 255, 255)  # Combinatie intre Red, Green si Blue de la 0 la 255
        self.negru = (0, 0, 0)
        self.rosu = (255, 0, 0)
        self.verde = (0, 255, 0)
        self.albastru = (0, 0, 255)
        self.ecran = pygame.display.set_mode((self.W, self.H))

        # Adaugare titlu si iconita
        pygame.display.set_caption("Epic Treasure Hunter Game")
        icon = pygame.image.load("imagine_iconita.png")
        pygame.display.set_icon(icon)

        # Adaugare imagini
        self.fundal = Obiect(0, 0, self.W, self.H, "imagine_fundal.jpg")
        self.comoara = Obiect(400, 300, 50, 50, "imagine_comoara.png")
        self.fundal_game_over = Obiect(0, 0, self.W, self.H, "imagine_fundal.png")

        # Adaugare sunet
        mixer.music.load("sunet_fundal.wav")
        mixer.music.play(-1)

        # Adaugare jucator (personajul pozitiv)
        self.jucator = Jucator(325, 50, 50, 50, "imagine_jucator.png", 10)
        self.directie_x_jucator = 0
        self.directie_y_jucator = 0
        
        # Adaugare inamic (personajul negativ)
        self.inamic = Jucator(375, 50, 50, 50, "imagine_inamic.png", 20)
        self.directie_x_inamic = 0
        self.directie_y_inamic = 0

        # Score
        self.score_value = 0

        # Game Over
        self.over_font = pygame.font.Font("arial.ttf", 32)

        # You won
        self.won_font = pygame.font.Font("arial.ttf", 10)
        self.won = 0

        # You lost
        self.lost_font = pygame.font.Font("arial.ttf", 20)
        self.lost = 0

        # Adaugare variabila de coliziune (pedeapsa)
        self.coliziune = False

        # Adaugare clock
        self.clock = pygame.time.Clock()  # De cate ore pe secunda se capteaza evenimentele?

    def game_over_text(self):
        over_text = self.over_font.render(f"GAME OVER! You are left with {self.score_value} points.", True, (255, 255, 255))
        self.ecran.blit(over_text, (100, 300))

    def won_text(self):
        won_text = self.won_font.render(f"You won {self.won} points!", True, (255, 255, 255))
        self.ecran.blit(won_text, (10, 10))

    def lost_text(self):
        lost_text = self.won_font.render(f"You lost {self.lost} points...", True, (255, 255, 255))
        self.ecran.blit(lost_text, (700, 10))

    def draw(self):
        # self.ecran.fill(albastru)
        self.ecran.blit(self.fundal.picture, (self.fundal.x, self.fundal.y))
        self.ecran.blit(self.comoara.picture, (self.comoara.x, self.comoara.y))
        self.ecran.blit(self.jucator.picture, (self.jucator.x, self.jucator.y))
        self.ecran.blit(self.inamic.picture, (self.inamic.x, self.inamic.y))
        self.won_text()
        self.lost_text()   
        pygame.display.update()

    def draw_game_over(self):
        self.ecran.blit(self.fundal_game_over.picture, (self.fundal_game_over.x, self.fundal_game_over.y))
        self.score_value = self.won - self.lost
        self.game_over_text()            
        pygame.display.update()

    # Bucla principala a jocului
    def main(self):
        """
        Vom crea bucla principala a jocului,
        fereastra va fi afisata in mod repetat, continuu.
        """
        while True:
            events = pygame.event.get()  # Capteaza evenimentele
            for event in events:
                if event.type == pygame.QUIT:  # Eveniment de tip QUIT
                    return  # Jocul se va termina
            if not self.coliziune:
                for event in events:
                    if event.type == pygame.KEYDOWN:  # Am apasat tastatura
                        if event.key == pygame.K_LEFT:  # Sageata din stanga
                            self.directie_x_inamic = -1
                            self.directie_y_inamic = 0
                        elif event.key == pygame.K_UP:  # Sageata de sus
                            self.directie_y_inamic = -1
                            self.directie_x_inamic = 0
                        elif event.key == pygame.K_RIGHT:  # Sageata din dreapta
                            self.directie_x_inamic = 1
                            self.directie_y_inamic = 0
                        elif event.key == pygame.K_DOWN:  # Sageata de jos
                            self.directie_y_inamic = 1
                            self.directie_x_inamic = 0
                        if event.key == pygame.K_a:  # Litera A
                            self.directie_x_jucator = -1
                            self.directie_y_jucator = 0
                        elif event.key == pygame.K_w:  # Litera W
                            self.directie_y_jucator = -1
                            self.directie_x_jucator = 0
                        elif event.key == pygame.K_d:  # Litera D
                            self.directie_x_jucator = 1
                            self.directie_y_jucator = 0
                        elif event.key == pygame.K_s:  # Litera S
                            self.directie_y_jucator = 1
                            self.directie_x_jucator = 0
                        elif event.key == pygame.K_SPACE:  # Spatiu
                            self.directie_y_inamic = -1
                            self.directie_x_inamic = 0
                            self.directie_y_jucator = -1
                            self.directie_x_jucator = 0
                    elif event.type == pygame.KEYUP:  # Am ridicat degetul de pe tastatura
                        if event.key in (
                            pygame.K_LEFT,
                            pygame.K_UP,
                            pygame.K_RIGHT,
                            pygame.K_DOWN,
                        ):
                            self.directie_x_inamic = 0
                            self.directie_y_inamic = 0
                        elif event.key in (pygame.K_a, pygame.K_w, pygame.K_d, pygame.K_s):
                            self.directie_x_jucator = 0
                            self.directie_y_jucator = 0
                self.inamic.move(
                    self.directie_x_inamic,
                    self.directie_y_inamic,
                    self.W,
                    self.H,
                )
                self.jucator.move(
                    self.directie_x_jucator,
                    self.directie_y_jucator,
                    self.W,
                    self.H,
                )
                if (
                    abs(self.comoara.x - self.jucator.x) <= 25
                    and abs(self.comoara.y - self.jucator.y) <= 25
                    # and not self.coliziune
                ):
                    ai_castigat = mixer.Sound("sunet_glont.wav")
                    ai_castigat.play()
                    self.won = self.won + 1
                elif (
                    abs(self.inamic.x - self.jucator.x) <= 25
                    and abs(self.inamic.y - self.jucator.y) <= 25
                ):
                    self.coliziune = True
                    joc_incheiat = mixer.Sound("sunet_explozie.wav")
                    joc_incheiat.play()
                    mixer.music.stop()
                    self.score_value = self.won - self.lost

                elif (
                    abs(self.comoara.x - self.inamic.x) <= 25
                    and abs(self.comoara.y - self.inamic.y) <= 25
                    # and not self.coliziune
                ):
                    joc_incheiat = mixer.Sound("sunet_glont.mp3")
                    joc_incheiat.play()
                    self.lost = self.lost + 1
                self.draw()
            else:
                self.draw_game_over()
            self.clock.tick(60)
