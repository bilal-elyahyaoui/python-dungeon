"""
Nom : El Yahyaoui
Prénom : Bilal
Matricule : 000539616
"""

from pos2d import Pos2D

class Box():
    """
    Représente un rectangle a l'aide du coin supérieur gauche
    et du coin inférieur droit.
    """
    def __init__(self, pos1:Pos2D, pos2:Pos2D):
        self.pos1 = pos1
        self.pos2 = pos2

    def get_pos1(self):                                           #Retourne la position du coin supérieur gauche du rectangle.
        return (self.pos1.get_pos_y(), self.pos1.get_pos_x())

    def get_pos2(self):                                           #Retourne la position du coin inférieur droit du rectangle.
        return (self.pos2.get_pos_y(), self.pos2.get_pos_x())
