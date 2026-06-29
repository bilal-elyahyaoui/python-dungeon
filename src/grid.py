"""
Nom : El Yahyaoui
Prénom : Bilal
Matricule : 000539616
"""

import random
from pos2d import Pos2D


class Node():
    """
    Représente un noeud dans le Donjon avec 4 booléens indiquant
    les endroits accessibles a partir de ce noeud.
    """
    def __init__(self, up= True, down= True, left= True, right= True):
        self.up = up
        self.down = down
        self.left = left
        self.right = right

    def get_up(self):                  #Retourne le booléen indiquant si la position au dessus est accessible.
        return self.up

    def get_down(self):                #Retourne le booléen indiquant si la position en dessous est accessible.
        return self.down

    def get_left(self):                #Retourne le booléen indiquant si la position a gauche est accessible.
        return self.left

    def get_right(self):               #Retourne le booléen indiquant si la position a droite est accessible.
        return self.right

    def set_up(self, newbool):         #Modifie la valeur du booléen indiquant si la position au dessus est accessible.
        self.up = newbool

    def set_down(self, newbool):       #Modifie la valeur du booléen indiquant si la position en dessous est accessible.
        self.down = newbool

    def set_left(self, newbool):       #Modifie la valeur du booléen indiquant si la position a gauche est accessible.
        self.left = newbool

    def set_right(self, newbool):      #Modifie la valeur du booléen indiquant si la position a droite est accessible.
        self.right = newbool


class Grid():
    """
    Est une liste de liste (matrice) avec comme éléments des objets
    de la classe Node() qui représente le donjon en mémoire.
    """
    def __init__(self, width, height):
        self.grid = []
        self.width = width
        self.height = height
        for i in range(height):
            grid2 = []
            for j in range(width):
                grid2.append(Node())
            self.grid.append(grid2)
        for ligne in self.grid:
            ligne[0].set_left(False)                            #Tout les Node() au debut de sous liste on leur 'Left' a False.
            ligne[width-1].set_right(False)                     #Tout les Node() en fin de sous liste on leur 'Right' a False.
        for point in self.grid[0]:
            point.set_up(False)                                 #Tout les Node() de la première sous liste on leur 'Up' a False.
        for point in self.grid[height-1]:
            point.set_down(False)                               #Tout les Node() de la dernière sous liste on leur 'Down' a false.

    def get_grid(self):                                         #Retourne la grille avec tout les Node().
        return self.grid

    def set_grid(self, newgrille):                              #Modifie la grille en une nouvelle grille.
        self.grid = newgrille

    def add_wall(self, pos1:Pos2D, pos2:Pos2D):
        """
        Méthode qui permet d'ajouter un mur dans le donjon
        en modifiant les Node() de deux position donnée
        en paramètre.
        """
        x1 = pos1.get_pos_x()
        y1 = pos1.get_pos_y()
        pos1 = (y1, x1)
        x2 = pos2.get_pos_x()
        y2 = pos2.get_pos_y()
        pos2 = (y2, x2)
        if pos1[0] == pos2[0]:
            if pos1[1] == pos2[1]-1:                            #Si pos1 se trouve a gauche de pos2.
                self.grid[pos1[0]][pos1[1]].set_right(False)
                self.grid[pos2[0]][pos2[1]].set_left(False)
            if pos1[1] == pos2[1]+1:                            #Si pos1 se trouve a droite de pos2.
                self.grid[pos1[0]][pos1[1]].set_left(False)
                self.grid[pos2[0]][pos2[1]].set_right(False)
        if pos1[1] == pos2[1]:
            if pos1[0] == pos2[0]-1:                            #Si pos1 se trouve au dessus de pos2.
                self.grid[pos1[0]][pos1[1]].set_down(False)
                self.grid[pos2[0]][pos2[1]].set_up(False)
            if pos1[0] == pos2[0]+1:                            #Si pos1 se trouve en dessous de pos2.
                self.grid[pos1[0]][pos1[1]].set_up(False)
                self.grid[pos2[0]][pos2[1]].set_down(False)

    def remove_wall(self, pos1, pos2):
        """
        Méthode qui permet de supprimer un mur dans le
        donjon en modifiant les Node() de deux position
        donnée en paramètre.
        """
        x1 = pos1.get_pos_x()
        y1 = pos1.get_pos_y()
        pos1 = (y1, x1)
        x2 = pos2.get_pos_x()
        y2 = pos2.get_pos_y()
        pos2 = (y2, x2)
        if pos1[0] == pos2[0]:
            if pos1[1] == pos2[1]-1:                            #Si pos1 se trouve a gauche de pos2.
                self.grid[pos1[0]][pos1[1]].set_right(True)
                self.grid[pos2[0]][pos2[1]].set_left(True)
            if pos1[1] == pos2[1]+1:                            #Si pos1 se trouve a droite de pos2.
                self.grid[pos1[0]][pos1[1]].set_left(True)
                self.grid[pos2[0]][pos2[1]].set_right(True)
        if pos1[1] == pos2[1]:
            if pos1[0] == pos2[0]-1:                            #Si pos1 se trouve au dessus de pos2.
                self.grid[pos1[0]][pos1[1]].set_down(True)
                self.grid[pos2[0]][pos2[1]].set_up(True)
            if pos1[0] == pos2[0]+1:                            #Si pos1 se trouve en dessous de pos2.
                self.grid[pos1[0]][pos1[1]].set_up(True)
                self.grid[pos2[0]][pos2[1]].set_down(True)

    def isolatebox(self, box):
        """
        Méthode qui permet d'ajouter un rectangle dans
        le donjon (pièce) en utilisant un objet de la
        classe Box().
        """
        pos1 = box.get_pos1()
        pos2 = box.get_pos2()
        for i in range(pos1[1], pos2[1]):                      #Ajout de tout les murs en haut de la pièce.
            self.grid[pos1[0]][i].set_up(False)
            self.grid[pos1[0]-1][i].set_down(False)
        for i in range(pos1[1], pos2[1]):                      #Ajout de tout les murs en bas de la pièce.
            self.grid[pos2[0]-1][i].set_down(False)
            self.grid[pos2[0]][i].set_up(False)
        for i in range(pos1[0], pos2[0]):                      #Ajout de tout les murs gauche de la pièce.
            self.grid[i][pos1[1]].set_left(False)
            self.grid[i][pos1[1]-1].set_right(False)
        for i in range(pos1[0], pos2[0]):                      #Ajout de tout les murs droit de la pièce.
            self.grid[i][pos2[1]-1].set_right(False)
            self.grid[i][pos2[1]].set_left(False)

    def accessible_neighbours(self, pos:Pos2D):
        """
        Méthode qui retourne une liste de toute les positions
        accessible a partir de la position donnée en paramètre.
        """
        x = pos.get_pos_x()
        y = pos.get_pos_y()
        pos = (x, y)
        access = []
        if self.grid[pos[1]][pos[0]].get_down() == True:       #Si il n'y a pas de mur en bas, on ajoute la position dans la liste.
            pos_up = Pos2D(pos[0], pos[1]+1)
            access.append(pos_up)
        if self.grid[pos[1]][pos[0]].get_up() == True:         #Si il n'y a pas de mur en haut, on ajoute la position dans la liste.
            pos_down = Pos2D(pos[0], pos[1]-1)
            access.append(pos_down)
        if self.grid[pos[1]][pos[0]].get_right() == True:      #Si il n'y a pas de mur a droite, on ajoute la position dans la liste.
            pos_left = Pos2D(pos[0]+1, pos[1])
            access.append(pos_left)
        if self.grid[pos[1]][pos[0]].get_left() == True:       #Si il n'y a pas de mur a gauche, on ajoute la position dans la liste.
            pos_right = Pos2D(pos[0]-1, pos[1])
            access.append(pos_right)
        return access

    def spanning_tree(self):
        """
        Méthode qui permet de renvoyer un arbre couvrant de la grille
        en faisant un parcour en profondeur
        """
        depart = Pos2D(0, 0)                                  #Point de départ du parcour en profondeur
        arbre_couvrant = Grid(self.width, self.height)        #Création d'une grille vide.
        arbre_couvrant.set_grid(self.grid)                    #Modification de c'ette grille pour qu'elle obtienne les éventuelles pièces mis préalablement.
        dico_pos = {}
        for i in range(len(self.grid)):
            for j in range(len(self.grid[0])):
                dico_pos[(j, i)] = []                         #Création d'un dictionnaire ayant comme clés toute les positions de la grille et comme valeurs une liste de toute les positions accessible a partir de la clé.

        def depth_First_Search(depart, dico_pos, arbre_couvrant, visited=None):
            """
            Fonction récursif permettant d'effectuer le parcour en profondeur.
            C'ette fonction recois la position courante qui va être traité,
            un dictionnaire représentant l'arbre couvrant, une grille et une liste
            de toute les positions déjà traité.
            """
            if visited is None:
                visited = []
            visited.append(depart)                            #Ajout de la position courante a la liste des positions déjà visiter.
            access = arbre_couvrant.accessible_neighbours(depart)
            random.shuffle(access)                            #Mélange toute les valeurs de liste des positions accessible a partir de la position courante.
            for next_pos in access:
                if next_pos not in visited:                   #Si la prochaine position n'a pas encore été visiter
                    x1 = depart.get_pos_x()
                    y1 = depart.get_pos_y()
                    x2 = next_pos.get_pos_x()
                    y2 = next_pos.get_pos_y()
                    dico_pos[(x1, y1)].append(next_pos)       #Ajout de la position choisit dans le dictionnaire avec la clés correspondante.
                    dico_pos[(x2, y2)].append(depart)
                    depth_First_Search(next_pos, dico_pos, arbre_couvrant, visited)    #Récursion
            return dico_pos

        dico_pos = depth_First_Search(depart, dico_pos, arbre_couvrant)    #Récuperation du dictionnaire avec toute les position accessible a partir d'une autre.
        for i in dico_pos:
            access = arbre_couvrant.accessible_neighbours(Pos2D(i[0], i[1]))
            for j in access:
                if j not in dico_pos[i] and dico_pos[i] != []:    #Si la position n'a pas été choisit par le parcour en profondeur et que la liste n'est pas vide.
                    arbre_couvrant.add_wall(j, Pos2D(i[0], i[1]))    #Ajout d'un mur dans la grille avec les 2 positions courantes.
        return arbre_couvrant
