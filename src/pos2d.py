"""
Nom : El Yahyaoui
Prénom : Bilal
Matricule : 000539616
"""

class Pos2D():
    """
    Représente les coordonnées d'un point dans le donjon.
    """
    def __init__(self, x, y):
        self.x = x
        self.y = y
        self.point = (x, y)

    def get_pos_x(self):       #Retourne l'abscisse du point.
        return self.x

    def get_pos_y(self):       #Retourne l'ordonnée du point.
        return self.y

    def __eq__(self, other):
        return self.point == other
