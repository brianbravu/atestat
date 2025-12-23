
'''
JOC:
1) setari (stabilesc caracteristicile: culori, sunete, imagini)
2) bucla principala (loop)
3) timpul (timer)
4) fereastra jocului
Exemple: motoare de jocuri
1) Unreal Engine (scripturi C++)
   64 bit
   cel putin 8 MB RAM
2) Unity (scripturi C#)   

01 Crearea ferestrei principale a jocului
   Se deschide fereastra, foarte rapid, apoi dispare.
02 Crearea buclei jocului (loop, while)
   Se va afisa fereastra in mod repetat. Blocaj.
   Putem inchide cu Ctrl+C.
   Ar trebui sa gestionam terminarea jocului (quit).
03 Crearea evenimentului quit.
   Am creat o functie ruleaza() care se termina cu return atunci
   cand este captat un eveniment de tip QUIT.
04 Creare clock (gestionarea timpului)
   De cate ori pe secunda se va executa bucla.
05 Desenarea imaginilor
   blit = engleza ("aruncarea" imaginii pe ecran)
06 Vom crea o clasa denumita Game, pe care o vom utiliza in programul
   principal al jocului.
07 Vom folosi clasa Obiect pentru a crea obiectele jocului: jucatori, inamici etc.
08 Punem jucatorii si implementam miscarea.
09 Punem inamicii si implementam miscarea.
10 Implementam ciocnirile (coliziuni).
'''

import pygame, sys, time
from pygame.locals import *
from obiect import Obiect
from jucator import Jucator
from inamic import Inamic
from ball import Ball
from random import seed
from random import randint

class Game:#structure Game {

    #Constructorul este acea functie (init) care se executa automat
    #la declararea obiectului.
    def __init__(self):
        self.sfarsit=False
        #Fereastra
        self.width=800
        self.height=800
        #RGB = Red Green Blue
        # 0 - 255
        self.alb=(255,255,255)#tuplu
        self.negru=(0,0,0)
        self.rosu=(255,0,0)
        self.verde=(50,255,120)
        self.albastru=(0,0,255)
        self.ecran=pygame.display.set_mode((self.width,self.height))

        #Setare titlu ecran
        pygame.display.set_caption('Football')

        # Setare text
        self.font = pygame.font.SysFont(None, 30)
        self.text = self.font.render('Atestat Game 2021', True, self.alb, self.albastru)
        self.textDreptunghi = self.text.get_rect()
        self.textDreptunghi.centerx = self.ecran.get_rect().centerx - self.width/2 + 100 #abscisa centrului dreptunghiului
        self.textDreptunghi.centery = self.ecran.get_rect().centery - self.height/2 + 10#ordonata centrului dreptunghiului

        self.text3 = self.font.render('', True, self.alb, self.albastru)
        self.textDreptunghi3 = self.text.get_rect()
        self.textDreptunghi3.centerx = self.ecran.get_rect().centerx- self.width/2 + 300
        self.textDreptunghi3.centery = self.ecran.get_rect().centery - self.height/2 + 300
        
        self.viatajucator1 = self.font.render('Jucator1:0', True, self.alb, self.albastru)
        self.textDreptunghiv1 = self.viatajucator1.get_rect()
        self.textDreptunghiv1.centerx = self.ecran.get_rect().centerx - self.width/2 + 100 #abscisa centrului dreptunghiului
        self.textDreptunghiv1.centery = self.ecran.get_rect().centery - self.height/2 + 770#ordonata centrului dreptunghiului
        
        self.viatajucator2 = self.font.render('Jucator2:0', True, self.alb, self.albastru)
        self.textDreptunghiv2 = self.viatajucator1.get_rect()
        self.textDreptunghiv2.centerx = self.ecran.get_rect().centerx - self.width/2 + 100 #abscisa centrului dreptunghiului
        self.textDreptunghiv2.centery = self.ecran.get_rect().centery - self.height/2 + 30#ordonata centrului dreptunghiului

        
        #creare clock
        self.clock=pygame.time.Clock()

        #creare imagini
        #fundal=pygame.image.load("fundal.png")
        #self.fundal=pygame.transform.scale(fundal,(self.width,self.height))
        self.fundal = Obiect(0,0,self.width,self.height,"fo.jpg")
        #comoara=pygame.image.load("imagine_comoara.png")
        #self.comoara=pygame.transform.scale(comoara,(50,50))
  
        self.ball = Ball(360,370,70,70,"minge.png",10)
        self.jucator1 = Jucator(370,700,50,50,"sonicb.png",10)
        self.jucator2 = Jucator(370,50,50,50,"sonic.png",10)
        self.inamic1 = Inamic(500,500,70,70,"inamic.png",10)
        self.inamic2 = Inamic(0,250,70,70,"inamic2.png",10)
        
        seed(101)

    #Desenarea elementelor grafice
    def deseneaza(self):
        #self.ecran.fill(verde)
        self.ecran.blit(self.fundal.picture,(0,0))
        self.ecran.blit(self.jucator1.picture,(self.jucator1.x,self.jucator1.y))
        self.ecran.blit(self.jucator2.picture,(self.jucator2.x,self.jucator2.y))
        self.ecran.blit(self.inamic1.picture,(self.inamic1.x,self.inamic1.y))
        self.ecran.blit(self.inamic2.picture,(self.inamic2.x,self.inamic2.y))
        self.ecran.blit(self.ball.picture,(self.ball.x,self.ball.y))
        
        #Setare desenare dreptunghiul de background al textului
        pygame.draw.rect(self.ecran, self.rosu,
                        (self.textDreptunghi.left - 10,
                         self.textDreptunghi.top - 10,
                         self.textDreptunghi.width + 20,
                         self.textDreptunghi.height + 20))
        self.ecran.blit(self.text, self.textDreptunghi)
        self.ecran.blit(self.text3, self.textDreptunghi3)
        self.ecran.blit(self.viatajucator1, self.textDreptunghiv1)
        self.ecran.blit(self.viatajucator2, self.textDreptunghiv2)
        '''self.ecran.blit(self.victorie, self.victorie1)'''
        
        pygame.display.update()

    def coliziune(self,obiect1,obiect2):
        if obiect1.y > (obiect2.y + obiect2.height):
            return False;
        if (obiect1.y + obiect1.height) < obiect2.y:
            return False;
        if obiect1.x > (obiect2.x + obiect2.width):
            return False;
        if (obiect1.x + obiect1.width) < obiect2.x:
            return False
        return True

    #Functie pentru bucla principala a jocului
    def ruleaza(self):
        directie_x_jucator1=0
        directie_y_jucator1=0
        directie_x_jucator2=0
        directie_y_jucator2=0
        directie_x_ball=0
        directie_y_ball=0
        
        while True:
            #captez evenimentele curente
            #events = lista de evenimente
            events=pygame.event.get()#capteaza evenimentele
            for event in events:
                if event.type==pygame.QUIT:
                    #QUIT: am apasat pe x (inchidere feresatra)
                    #   am tastat Alt+F4
                    return
                elif event.type==pygame.KEYDOWN: #apasare tasta
                    if event.key==pygame.K_LEFT and not self.coliziune(self.jucator1,self.ball): #sageata stanga
                        directie_x_jucator1=-1
                    elif event.key==pygame.K_LEFT and self.coliziune(self.jucator1,self.ball):
                        directie_x_jucator1=-1
                        self.ball.x=self.jucator1.x
                        self.ball.duceminge=True
                    elif event.key==pygame.K_RIGHT and not self.coliziune(self.jucator1,self.ball):
                        directie_x_jucator1=1
                    elif event.key==pygame.K_RIGHT and self.coliziune(self.jucator1,self.ball):
                        directie_x_jucator1=1
                        self.ball.x=self.jucator1.x
                        self.ball.duceminge=True
                    elif event.key==pygame.K_UP and not self.coliziune(self.jucator1,self.ball):
                        directie_y_jucator1=-1
                    elif event.key==pygame.K_UP and self.coliziune(self.jucator1,self.ball):
                        directie_y_jucator1=-1
                        self.ball.y=self.jucator1.y-45
                        self.ball.duceminge=True
                    elif event.key==pygame.K_DOWN and not self.coliziune(self.jucator1,self.ball):
                        directie_y_jucator1=1
                    elif event.key==pygame.K_DOWN and self.coliziune(self.jucator1,self.ball):
                        directie_y_jucator1=1
                        self.ball.y=self.jucator1.y-45
                        self.ball.duceminge=True
                        
                    elif event.key==pygame.K_a and not self.coliziune(self.jucator2,self.ball):
                        directie_x_jucator2=-1
                    elif event.key==pygame.K_a and self.coliziune(self.jucator2,self.ball):
                        directie_x_jucator2=-1
                        self.ball.x=self.jucator2.x
                        self.ball.duceminge2=True
                    elif event.key==pygame.K_d and not self.coliziune(self.jucator2,self.ball):
                        directie_x_jucator2=1
                    elif event.key==pygame.K_d and self.coliziune(self.jucator2,self.ball):
                        directie_x_jucator2=1
                        self.ball.x=self.jucator2.x
                        self.ball.duceminge2=True
                    elif event.key==pygame.K_w and not self.coliziune(self.jucator2,self.ball):
                        directie_y_jucator2=-1
                    elif event.key==pygame.K_w and self.coliziune(self.jucator2,self.ball):
                        directie_y_jucator2=-1
                        self.ball.y=self.jucator2.y+45
                        self.ball.duceminge2=True
                    elif event.key==pygame.K_s and not self.coliziune(self.jucator2,self.ball):
                        directie_y_jucator2=1
                    elif event.key==pygame.K_s and self.coliziune(self.jucator2,self.ball):
                        directie_y_jucator2=1
                        self.ball.y=self.jucator2.y+45
                        self.ball.duceminge2=True
                        
                    elif event.key==pygame.K_SPACE and self.coliziune(self.jucator2,self.ball):
                        self.ball.y=self.ball.y+50
                        self.ball.viteza=10
                    elif event.key==pygame.K_RETURN and self.coliziune(self.jucator1,self.ball):
                        self.ball.y=self.ball.y-50
                        self.ball.viteza=-10

                    elif event.key==pygame.K_p and self.jucator1.viata ==5 :
                         self.text3=self.font.render('A castigat jucatorul 1   JUCATI DIN NOU? Daca da, apasati P',True, self.alb, self.albastru )
                         self.ecran.blit(self.text3, self.textDreptunghi3)
                         pygame.display.update()
                         self.jucator2.x=370
                         self.jucator2.y=50
                         self.jucator1.x=372
                         self.jucator1.y=700
                         self.ball.x=360
                         self.ball.y=370
                         self.jucator1.viata=0
                         self.jucator2.viata=0
                         self.viatajucator1 = self.font.render('Jucaror1: 0', True, self.alb, self.albastru)
                         self.ecran.blit(self.viatajucator1, self.textDreptunghiv1)
                         pygame.display.update()
                         self.text3=self.font.render('',True, self.alb, self.albastru )
                         self.ecran.blit(self.text3, self.textDreptunghi3)
                         pygame.display.update()
                                    
                    elif event.key==pygame.K_p and self.jucator2.viata ==5 :
                     self.text3=self.font.render('A castigat jucatorul 2   JUCATI DIN NOU? Daca da, apasati P',True, self.alb, self.albastru )
                     self.ecran.blit(self.text3, self.textDreptunghi3)
                     pygame.display.update()
                     self.jucator2.x=370
                     self.jucator2.y=50
                     self.jucator1.x=372
                     self.jucator1.y=700
                     self.ball.x=360
                     self.ball.y=370
                     self.jucator1.viata=0
                     self.jucator2.viata=0
                     self.viatajucator1 = self.font.render('Jucator2: 0', True, self.alb, self.albastru)
                     self.ecran.blit(self.viatajucator1, self.textDreptunghiv1)
                     pygame.display.update()
                     self.text3=self.font.render('',True, self.alb, self.albastru )
                     self.ecran.blit(self.text3, self.textDreptunghi3)
                     pygame.display.update()



                if self.ball.x < 30 or self.ball.x > 730:
                    self.jucator2.x=370
                    self.jucator2.y=50
                    self.jucator1.x=372
                    self.jucator1.y=700
                    self.ball.x=360
                    self.ball.y=370
                    self.ball.viteza=0
                if self.ball.y < 30 or self.ball.y > 730:
                    self.jucator2.x=370
                    self.jucator2.y=50
                    self.jucator1.x=372
                    self.jucator1.y=700
                    self.ball.x=360
                    self.ball.y=370
                    self.ball.viteza=0

                        
                elif event.type==pygame.KEYUP: #am dat drumul la tasta
                    if    event.key==pygame.K_LEFT \
                       or event.key==pygame.K_RIGHT \
                       or event.key==pygame.K_UP \
                       or event.key==pygame.K_DOWN \
                       or event.key==pygame.K_a \
                       or event.key==pygame.K_d \
                       or event.key==pygame.K_w \
                       or event.key==pygame.K_s:
                        directie_x_jucator1=0
                        directie_y_jucator1=0
                        directie_x_jucator2=0
                        directie_y_jucator2=0
                        directie_y_ball=0
                        
                        self.ball.duceminge=False
                        self.ball.duceminge2=False
                        

            self.jucator1.miscare(directie_x_jucator1,directie_y_jucator1,780,780)
            self.jucator2.miscare(directie_x_jucator2,directie_y_jucator2,780,780)
            self.inamic1.miscare(self.width)
            self.inamic2.miscare(self.width)
            self.ball.miscare2(self.height)
            if self.ball.duceminge and self.ball.duceminge2:
                self.ball.x=randint(0, self.width) 
                self.jucator1.x=self.jucator1.x-50
                self.jucator2.x=self.jucator2.x+50
                self.jucator1.y=self.jucator1.y-20
                self.jucator2.y=self.jucator2.y+20
            elif self.ball.duceminge and not self.ball.duceminge2:
                self.ball.y=self.jucator1.y-45
                self.ball.x=self.jucator1.x
            elif self.ball.duceminge2 and not self.ball.duceminge:
                self.ball.y=self.jucator2.y+45
                self.ball.x=self.jucator2.x
            #
            


            if self.coliziune(self.jucator1,self.jucator2):
                self.jucator1.x=370
                self.jucator1.y=700
                self.jucator2.x=370
                self.jucator2.y=50
                

                #return
         
            elif self.coliziune(self.jucator1,self.inamic1):

                self.jucator1.x=370
                self.jucator1.y=700


            elif self.coliziune(self.jucator1,self.inamic2):
                
                self.jucator1.x=370
                self.jucator1.y=700
                self.jucator2.x=370
                self.jucator2.y=50
  
                    
            elif self.coliziune(self.jucator1,self.inamic1):

                self.jucator1.x=370
                self.jucator1.y=700
                       
            elif self.coliziune(self.jucator2,self.inamic1):
                   self.jucator2.x=370
                   self.jucator2.y=50


                    
            elif self.coliziune(self.jucator2,self.inamic2):

                 self.jucator2.x=370
                 self.jucator2.y=50


            elif self.coliziune(self.ball,self.inamic2):
            
                self.ball.x = self.ball.x + self.ball.x - self.inamic2.x
                self.ball.y = self.ball.y + self.ball.y - self.inamic2.y
                if self.ball.x < 20 or self.ball.x > 730:
                    self.jucator2.x=370
                    self.jucator2.y=50
                    self.jucator1.x=372
                    self.jucator1.y=700
                    self.ball.x=360
                    self.ball.y=370
                if self.ball.y < 20 or self.ball.y > 730:
                    self.jucator2.x=370
                    self.jucator2.y=50
                    self.jucator1.x=372
                    self.jucator1.y=700
                    self.ball.x=360
                    self.ball.y=370

            elif self.coliziune(self.ball,self.inamic1):
            
                self.ball.x = self.ball.x + self.ball.x - self.inamic1.x
                self.ball.y = self.ball.y + self.ball.y - self.inamic1.y
                if self.ball.x < 30 or self.ball.x > 730:
                    self.jucator2.x=370
                    self.jucator2.y=50
                    self.jucator1.x=372
                    self.jucator1.y=700
                    self.ball.x=360
                    self.ball.y=370
                if self.ball.y < 30 or self.ball.y > 730:
                    self.jucator2.x=370
                    self.jucator2.y=50
                    self.jucator1.x=372
                    self.jucator1.y=700
                    self.ball.x=360
                    self.ball.y=370

                
                        #coliziune jucator-minge
            elif self.coliziune(self.jucator2,self.ball):
                self.ball.miscare = True
                self.ball.viteza=0

                if self.ball.x < 30 or self.ball.x > 730:
                    self.jucator2.x=370
                    self.jucator2.y=50
                    self.jucator1.x=372
                    self.jucator1.y=700
                    self.ball.x=360
                    self.ball.y=370
                if self.ball.y < 30 or self.ball.y > 730:
                    self.jucator2.x=370
                    self.jucator2.y=50
                    self.jucator1.x=372
                    self.jucator1.y=700
                    self.ball.x=360
                    self.ball.y=370
                
                    
                
            elif self.coliziune(self.jucator1,self.ball):
                self.ball.miscare = True
                self.ball.viteza=0

                if self.ball.x < 30 or self.ball.x > 730:
                    self.jucator2.x=370
                    self.jucator2.y=50
                    self.jucator1.x=372
                    self.jucator1.y=700
                    self.ball.x=360
                    self.ball.y=370
                if self.ball.y < 30 or self.ball.y > 730:
                    self.jucator2.x=370
                    self.jucator2.y=50
                    self.jucator1.x=372
                    self.jucator1.y=700
                    self.ball.x=360
                    self.ball.y=370


            '''if self.coliziune(self.jucator1,self.ball) and self.coliziune(self.jucator2,self.ball) :
                self.ball.x = self.ball.x + self.ball.x - self.jucator1.x
                self.ball.y = self.ball.y + self.ball.y - self.jucator2.y'''

                

            if self.ball.x>=310 and self.ball.x<=440 and self.ball.y<40:
                self.jucator1.viata=self.jucator1.viata + 1
                self.viatajucator1=self.font.render('Jucator1:' + str(self.jucator1.viata), True, self.alb, self.albastru)
                self.jucator2.x=370
                self.jucator2.y=50
                self.jucator1.x=372
                self.jucator1.y=700
                self.ball.x=360
                self.ball.y=370
                self.ball.miscare = False
                if self.jucator1.viata ==5 :
                     self.viatajucator1 = self.font.render('A castigat jucatorul 1', True, self.alb, self.albastru)
                     self.ecran.blit(self.viatajucator1, self.textDreptunghiv1)
                     pygame.display.update()
                     self.text3=self.font.render('A castigat jucatorul 1   JUCATI DIN NOU? Daca da, apasati P',True, self.alb, self.albastru )
                     self.ecran.blit(self.text3, self.textDreptunghi3)
                     pygame.display.update()
                     
                     
            if self.ball.x>=310 and self.ball.x<=440 and self.ball.y>730:
                self.jucator2.viata=self.jucator2.viata + 1
                self.viatajucator2=self.font.render('Jucator2:' + str(self.jucator2.viata), True, self.alb, self.albastru)
                self.jucator2.x=370
                self.jucator2.y=50
                self.jucator1.x=370
                self.jucator1.y=700
                self.ball.x=360
                self.ball.y=372
                self.ball.miscare = False
                if self.jucator2.viata == 5:
                    self.viatajucator1 = self.font.render('A castigat jucatorul 2', True, self.alb, self.albastru)
                    self.ecran.blit(self.viatajucator2, self.textDreptunghiv1)
                    pygame.display.update()
                    self.text3=self.font.render('A castigat jucatorul 1   JUCATI DIN NOU? Daca da, apasati P',True, self.alb, self.albastru )
                    self.ecran.blit(self.text3, self.textDreptunghi3)
                    pygame.display.update()
                
            if self.ball.x < 30 or self.ball.x > 730:
                    self.jucator2.x=370
                    self.jucator2.y=50
                    self.jucator1.x=372
                    self.jucator1.y=700
                    self.ball.x=360
                    self.ball.y=370
                    self.ball.viteza=0
            if self.ball.y < 30 or self.ball.y > 730:
                    self.jucator2.x=370
                    self.jucator2.y=50
                    self.jucator1.x=372
                    self.jucator1.y=700
                    self.ball.x=360
                    self.ball.y=370
                    self.ball.viteza=0

            #print(self.jucator2.x)
            #print(self.jucator2.y)
                
                
          
            
            self.deseneaza()

            #clock
            self.clock.tick(60)
        
