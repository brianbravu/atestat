from obiect import Obiect

class Ball(Obiect):

    def __init__(self,x,y,L,l,cale_picture,viteza):
        super().__init__(x,y,L,l,cale_picture)
        self.viteza = viteza
        self.miscare = False
        self.duceminge = False
        self.duceminge2 = False
    def miscare2(self,max_L):
        if self.miscare:
            ''' if self.y <= 10:
                self.x=400
                self.y=400
                self.miscate = False
            elif self.y >= max_L - self.height:
                self.x=400
                self.y=400
                self.miscate = False '''
            self.y = self.y + self.viteza
