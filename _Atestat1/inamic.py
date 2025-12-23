''' Vom implementa clasa Inamic, derivata din clasa Obiect.
'''

from obiect import Obiect

class Inamic(Obiect):

    def __init__(self,x,y,L,l,cale_picture,viteza):
        super().__init__(x,y,L,l,cale_picture)
        self.viteza = viteza

    def miscare(self,max_L):
        #Se deplaseaza doar pe orizontala.
        if self.x <= 10:
            self.viteza = abs(self.viteza)
        elif self.x >= max_L - self.width:
            self.viteza = -self.viteza
        self.x = self.x + self.viteza
    
