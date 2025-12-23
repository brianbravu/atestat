""" Vom crea clasa Jucator, derivata din clasa Obiect.
    Vom adauga campuri si metode suplimentare
"""

from obiect import Obiect


class Jucator(Obiect):
    def __init__(self, x, y, L, l, picture_path, viteza):
        super().__init__(x, y, L, l, picture_path)
        self.viteza = viteza

    def move(self, directie_x, directie_y, max_L, max_l):
        if (
            (self.x <= max_L - self.width and directie_x > 0)
            or (self.x >= 10 and directie_x < 0)
            or (self.y <= max_l - self.height and directie_y > 0)
            or (self.y >= 10 and directie_y < 0)
        ):
            self.x = self.x + directie_x * self.viteza
            self.y = self.y + directie_y * self.viteza
            # directie_x = -1 (la stanga)
            # directie_y = -1 (in sus)
            # directie_x = 1 (la dreapta)
            # directie_y = 1 (in jos)
