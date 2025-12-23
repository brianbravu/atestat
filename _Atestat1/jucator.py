''' Vom crea clasa Jucator, care este derivata din clasa Obiect.
    Vom implementa limitarea miscarii.
'''

from obiect import Obiect #x,y,L,l,cale_picture

class Jucator(Obiect): #class Jucator {

    def __init__(self,x,y,L,l,cale_picture,viteza):
        super().__init__(x,y,L,l,cale_picture)#executa constructorul clasei superioare
        self.viteza = viteza
        self.viata = 0
        #viteza = nr. de pixeli cu care se deplaseaza la un click

    def miscare(self,directie_x,directie_y,max_L,max_l):
        if self.y >= max_l - self.height and directie_y == 1 or \
           self.y <= 10 and directie_y == -1 or \
           self.x >= max_L - self.width and directie_x == 1 or \
           self.x <= 10 and directie_x == -1:
            return
        self.x += (directie_x * self.viteza)
        self.y += (directie_y * self.viteza)


        ''' directie_x = -1 (la stanga)
            directie_x = +1 (la dreapta)
            directie_y = -1 (in sus)
            directie_y = +1 (in jos)
        '''


        ''' directie_x = -1 (la stanga)
            directie_x = +1 (la dreapta)
            directie_y = -1 (in sus)
            directie_y = +1 (in jos)
        '''
