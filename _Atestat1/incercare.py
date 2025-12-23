import pygame
from game import Game

pygame.init()


import turtle

def __init__(self):
    
    self.jucator3 = Jucator(200,750,50,50,"sonic.png",10)

# boundary collison with ball

def collide():

    if self.jucator3.ycor() <= -230 and self.jucator3.xcor() > 0:

        self.jucator3.sety(-230)

        self.jucator3.dy *= -1

    elif self.jucator3.ycor() <= -230 and self.jucator3.xcor() < 0:

        self.jucator3.sety(-230)

        self.jucator3.dy *= -1

    elif self.jucator3.ycor() >= 230 and self.jucator3.xcor() > 0:

        self.jucator3.sety(230)

        self.jucator3.dy *= -1

    elif self.jucator3.ycor() >= 230 and self.jucator3.xcor() < 0:

        self.jucator3.sety(230)

        self.jucator3.dy *= -1

    elif self.jucator3.xcor() <= -500 and self.jucator3.ycor() < 270 and self.jucator3.ycor() > 135:

        self.jucator3.speed(1)

        self.jucator3.home()

    elif self.jucator3.xcor() >= 500 and self.jucator3.ycor() < 270 and self.jucator3.ycor() > 135:

        self.jucator3.speed(1)

        self.jucator3.home()

    elif self.jucator3.xcor() <= -500 and self.jucator3.ycor() > -270 and self.jucator3.ycor() < -135:

        self.jucator3.speed(1)

        self.jucator3.home()

    elif self.jucator3.xcor() >= 500 and self.jucator3.ycor() > -270 and self.jucator3.ycor() < -135:

        self.jucator3.speed(1)

        self.jucator3.home()


                

while True:
    
    self.jucator3.setx(self.jucator3.xcor() + self.jucator3.dx)

    self.jucator3.sety(self.jucator3.ycor() + self.jucator3.dy)



    collide()

    if self.jucator3.xcor() <= -400 and self.jucator3.xcor() >= -500 and self.jucator2.ycor() <=  135 and self.jucator3.ycor() >= -135:


        time.sleep(2)


        self.jucator3.speed(1)

        self.jucator3.home()

        self.jucator3.right(120)

        score += 1


        scoreq = "GOAL: %s" %score

        s1.write( scoreq , False , align = 'left' , font = ('courier' , 16 , 'normal'))

        if score >= 3:

            pen.write('PLAYER 2 WINS' , align = 'center' , font = ('arial' , 26 ,'normal'))

            time.sleep(2)

            turtle.bye()

    if self.jucator3.xcor() <= 500 and self.jucator3.xcor() >= 400 and self.jucator3.ycor() <=  135 and self.jucator3.ycor() >= -135:

        pen.write('GOAL BY PLAYER 1!' , align = 'center' , font = ('arial' , 26 ,'normal'))

        time.sleep(2)

        pen.undo()

        self.jucator3.speed(1)

        self.jucator3.home()

        self.jucator3.left(120)

        scoree += 1

    

        scorea = "GOAL: %s" %scoree

        s2.write( scorea , False , align = 'left' , font = ('courier' , 16 , 'normal'))

        if scoree >= 3:

            pen.write('PLAYER 1 WINS' , align = 'center' , font = ('arial' , 26 ,'normal'))

            time.sleep(2)

            turtle.bye()

joc = Game()
joc.ruleaza()

pygame.quit()
