"""
Nom : El Yahyaoui
Prénom : Bilal
Matricule : 000539616
"""

import random
from pos2d import Pos2D

class Player():
    """
    Représente le joueur se trouvant dans le donjon
    """
    def __init__(self, grid):
        self.grid = grid

    def move(self, actual_pose, choice):
        """
        Méthode qui permet de deplacer le personnage dans le
        donjon sans qu'il traverse un mur. C'ette méthode prend
        la position courante du personnage et renvoie la prochaine
        position du personnage.
        """
        node = self.grid[actual_pose.get_pos_y()][actual_pose.get_pos_x()]
        next_pos = None
        if choice == "z":
            if node.get_up() == True:                                                   #Si il n'y pas de mur au dessus du personnage, il peut y accéder.
                next_pos = Pos2D(actual_pose.get_pos_x(), actual_pose.get_pos_y()-1)
        elif choice == "s":
            if node.get_down() == True:                                                 #Si il n'y pas de mur en dessous du personnage, il peut y accéder.
                next_pos = Pos2D(actual_pose.get_pos_x(), actual_pose.get_pos_y()+1)
        elif choice == "d":
            if node.get_right() == True:                                                #Si il n'y pas de mur à droite du personnage, il peut y accéder.
                next_pos = Pos2D(actual_pose.get_pos_x()+1, actual_pose.get_pos_y())
        elif choice == "q":
            if node.get_left() == True:                                                 #Si il n'y pas de mur à gauche du personnage, il peut y accéder.
                next_pos = Pos2D(actual_pose.get_pos_x()-1, actual_pose.get_pos_y())
        return next_pos

class Ghost():
    """
    Représente les fantômes qui se deplace aléatoirement
    dans le donjon.
    """
    def __init__(self, grid):
        self.grid = grid

    def movement(self, list_ghosts, wall):
        """
        Méthode qui permet de déplacer les fantômes dans le
        donjon de manière aléatoire. C'ette méthode prend une
        liste des positions des fantômes et renvoie une liste des
        nouvelles positions des fantômes.
        """
        for ghost in list_ghosts:
            if wall == True:                                                           #Si les fantômes ont le droit de traverser les murs.
                fantome = (ghost.get_pos_x(), ghost.get_pos_y())
                possible_pos = []                                                      #Création d'une liste qui va contenir les position possible ou le fantôme a accès.
                if 0 <= fantome[0]+1 < len(self.grid[0]):
                    if 0 <= fantome[1] < len(self.grid):
                        possible_pos.append(Pos2D(fantome[0]+1, fantome[1]))
                if 0 <= fantome[0]-1< len(self.grid[0]):
                    if 0 <= fantome[1] < len(self.grid):
                        possible_pos.append(Pos2D(fantome[0]-1, fantome[1]))
                if 0 <= fantome[0] < len(self.grid[0]):
                    if 0 <= fantome[1]+1 < len(self.grid):
                        possible_pos.append(Pos2D(fantome[0], fantome[1]+1))
                if 0 <= fantome[0] < len(self.grid[0]):
                    if 0 <= fantome[1]-1 < len(self.grid):
                        possible_pos.append(Pos2D(fantome[0], fantome[1]-1))
                choix = random.choice(possible_pos)                                    #Choix d'une position parmis les position possible.
                indice = list_ghosts.index(ghost)
                list_ghosts[indice] = choix
            else:                                                                      #Si les fantômes n'ont pas le droit de traverser les murs.
                node = self.grid[ghost.get_pos_y()][ghost.get_pos_x()]
                possible_pos = []                                                      #Création d'une liste qui va contenir les position possible ou le fantôme a accès.
                if node.get_up() == True:
                    possible_pos.append(Pos2D(ghost.get_pos_x(), ghost.get_pos_y()-1))
                if node.get_down() == True:
                    possible_pos.append(Pos2D(ghost.get_pos_x(), ghost.get_pos_y()+1))
                if node.get_right() == True:
                    possible_pos.append(Pos2D(ghost.get_pos_x()+1, ghost.get_pos_y()))
                if node.get_left() == True:
                    possible_pos.append(Pos2D(ghost.get_pos_x()-1, ghost.get_pos_y()))
                choix = random.choice(possible_pos)                                    #Choix d'une position parmis les position possible.
                indice = list_ghosts.index(ghost)
                list_ghosts[indice] = choix
        return list_ghosts
