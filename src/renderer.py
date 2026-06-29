"""
Nom : El Yahyaoui
Prénom : Bilal
Matricule : 000539616
"""

from grid import Grid
from grid import Node
from pos2d import Pos2D
from copy import deepcopy


class GridRenderer():
    """
    Classe servant a afficher le donjon uniquement avec
    des print et en utilisant un objet de la classe Grid.
    """
    def __init__(self, grid:Grid):
        self.grid = grid.get_grid()
        self.start = None
        self.exit = None
        self.bonuses = None
        self.ghosts = None

    def set_special_position(self, start, exit, bonuses, ghosts):                       #Modifie les positions de depart, de sortie, des bonus et des fantômes.
        self.start = start
        self.exit = exit
        self.bonuses = bonuses
        self.ghosts = ghosts

    def show(self):
        """
        Méthode qui permet l'affichage du donjon en output.
        """
        for i in range(len(self.grid)+1):
            for j in range(len(self.grid[0])+1):
                if i == 0:                                                      #Morceau de code qui print l'extremité haut du donjon.
                    if self.grid[i][j-1].get_up() == False:
                        if j == 0:
                            print("┌", end="───")
                        elif j == len(self.grid[0]):
                            print("┐", end="")
                        elif self.grid[i][j].get_left() == True:
                            print("─", end="───")
                        elif self.grid[i][j].get_left() == False:
                            print("┬", end="───")
                    else:
                        print(" ", end="   ")

                elif i == len(self.grid):                                       #Morceau de code qui print l'extremité bas du donjon.
                    if self.grid[i-1][j-1].get_down() == False:
                        if j == 0:
                            print("└", end="───")
                        elif j == len(self.grid[0]):
                            print("┘", end="")
                        elif self.grid[i-1][j].get_left() == True:
                            print("─", end="───")
                        elif self.grid[i-1][j].get_left() == False:
                            print("┴", end="───")
                    else:
                        print(" ", end="   ")

                elif j == 0:                                                    #Morceau de code qui print l'extremité gauche du donjon.
                    if self.grid[i][j].get_left() == False:
                        if self.grid[i][j].get_up() == True:
                            print("│", end="   ")
                        elif self.grid[i][j].get_up() == False:
                            print("├", end="───")
                    else:
                        print(" ", end="   ")

                elif j == len(self.grid[0]):                                    #Morceau de code qui print l'extremité droit du donjon.
                    if self.grid[i][j-1].get_right() == False:
                        if self.grid[i][j-1].get_up() == True:
                            print("│", end="")
                        elif self.grid[i][j-1].get_up() == False:
                            print("┤", end="")
                    else:
                        print(" ", end="   ")

                else:                                                           #Morceau de code qui print l'interieur du donnjon.
                    Gauche = self.grid[i][j].get_left()
                    Droite = self.grid[i-1][j-1].get_right()
                    Haut = self.grid[i][j].get_up()
                    Bas = self.grid[i-1][j-1].get_down()
                    if Haut == False and Bas == Gauche == Droite == True:
                        print(" ", end="───")
                    elif Gauche == False and Haut == Bas == Droite == True:
                        print(" ", end="   ")
                    elif Bas == False and Haut == Gauche == Droite == True:
                        print(" ", end="   ")
                    elif Droite == False and Haut == Gauche == Bas == True:
                        print(" ", end="   ")
                    elif Haut == Droite == False and Bas == Gauche == True:
                        print("└", end="───")
                    elif Gauche == Droite == False and Haut == Bas == True:
                        print("│", end="   ")
                    elif Haut == Gauche == False and Bas == Droite == True:
                        print("┌", end="───")
                    elif Bas == Droite == False and Gauche == Haut == True:
                        print("┘", end="   ")
                    elif Bas == Gauche == False and Haut == Droite == True:
                        print("┐", end="   ")
                    elif Haut == Bas == False and Droite == Gauche == True:
                        print("─", end="───")
                    elif Droite == True and Gauche == Haut == Bas == False:
                        print("┬", end="───")
                    elif Gauche == True and Droite == Haut == Bas == False:
                        print("┴", end="───")
                    elif Bas == True and Droite == Haut == Gauche == False:
                        print("├", end="───")
                    elif Haut == True and Droite == Bas == Gauche == False:
                        print("┤", end="   ")
                    elif Haut == Bas == Droite == Gauche == False:
                        print("┼", end="───")
                    elif Haut == Bas == Droite == Gauche == True:
                        print(" ", end="   ")

            if i != len(self.grid):                                            #Morceau de code qui print le contenu d'une position.
                print()
                for j in range(len(self.grid[0])+1):
                    if Pos2D(j, i) == self.start:
                        x = " X "
                    elif Pos2D(j, i) == self.exit:
                        x = " # "
                    elif Pos2D(j, i) in self.bonuses:
                        x = " @ "
                    elif Pos2D(j, i) in self.ghosts:
                        x = " G "
                    else:
                        x = "   "

                    if j == 0:
                        if self.grid[i][j].get_left() == False:
                            print("│", end=x)
                        else:
                            print(" ", end="   ")
                    elif j == len(self.grid[0]):
                        if self.grid[i][j-1].get_left() == False:
                            print("│", end=x)
                        elif self.grid[i][j-1].get_right() == False:
                            print("│", end=x)
                    elif self.grid[i][j].get_left() == False:
                        print("│", end=x)
                    else:
                        print(" ", end=x)
                print()
        print()


class Renderer():
    """
    Classe permettant d'afficher seulement les murs se trouvant
    dans un certain rayon du personnage.
    """
    def __init__(self, grid, view_radius, pos_perso, exit_position, list_bonuses, list_ghosts):
        self.grid = deepcopy(grid.get_grid())
        self.vew_radius = view_radius
        self.pos_perso = pos_perso
        self.exit = exit_position
        self.liste_bonuses = []
        for pos in list_bonuses:
            self.liste_bonuses.append(pos)
        self.list_ghosts = []
        for pos in list_ghosts:
            self.list_ghosts.append(pos)

    def affiche(self):
        """
        Méthode qui effectue l'affichage du donjon
        sur un certain rayon autour du personnage.
        """
        n_pos_radius = self.vew_radius // 2
        pos1 = (self.pos_perso.get_pos_x()-n_pos_radius, self.pos_perso.get_pos_y()-n_pos_radius)    #Position la plus eloignée en haut a gauche de la vision du personnage.
        pos2 = (self.pos_perso.get_pos_x()+n_pos_radius, self.pos_perso.get_pos_y()+n_pos_radius)    #Position la plus eloignée en bas a droite de la vision du personnage.
        list_pos = []
        for i in range(pos1[1], pos2[1]+1):
            for j in range(pos1[0], pos2[0]+1):
                if 0 <= i < len(self.grid) and 0 <= j < len(self.grid[0]):
                    list_pos.append((j, i))                                       #Création d'une liste contenant toute les positions que le personnage peut voir.
        for i in range(len(self.grid)):
            for j in range(len(self.grid[0])):
                if (j, i) not in list_pos:                                        #Si la position ne doit pas être visible par le personnage.
                    self.grid[i][j] = Node()                                      #Lui accorder un Node avec les 4 booléens a True.
                    if Pos2D(j, i) == self.exit:
                        self.exit = None                                          #Si la sortie n'est pas dans le champ de vision, le mettre a None.
                    for pos in range(len(self.liste_bonuses)):
                        if Pos2D(j, i) == self.liste_bonuses[pos]:
                            self.liste_bonuses[pos] = None                        #Si les Bonus ne sont pas dans le champ de vision, les mettre a None.
                    for pos in range(len(self.list_ghosts)):
                        if Pos2D(j, i) == self.list_ghosts[pos]:                  #Si les Fantomes ne sont pas dans le champ de vision, les mettre a None.
                            self.list_ghosts[pos] = None
        ma_grid = Grid(len(self.grid), len(self.grid[0]))                         #Création d'une grille vide.
        ma_grid.set_grid(self.grid)                                               #Modifiacation de la grille pour afficher seulement les positions qui peuvent être visibles.
        donjon = GridRenderer(ma_grid)
        donjon.set_special_position(self.pos_perso, self.exit, self.liste_bonuses, self.list_ghosts)   #Modification des positions spéciales
        donjon.show()                                                             #Affichage du donjon
