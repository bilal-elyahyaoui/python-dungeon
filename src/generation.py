"""
Nom : El Yahyaoui
Prénom : Bilal
Matricule : 000539616
"""

import random
from grid import Grid
from pos2d import Pos2D
from box import Box


class DungeonGenerator():
    """
    Class qui genere le donjon avec le bon nombre de pièce,
    les bonnes dimension et le bon nombre d'ouverture.
    """
    def __init__(self, params):
        self.args = params

    def generate(self):
        """
        Fonction qui genere le donjon avec les pièces.
        """
        grid1 = Grid(int(self.args.width), int(self.args.height))
        grid2 = Grid(int(self.args.width), int(self.args.height))
        dico_dungeon = {}
        list_room = []
        while len(list_room) != int(self.args.rooms):                             #Tant que le bon nombre de pièce n'a pas encore été ajouter a liste_room.
            dimension_x = random.randint(int(self.args.minwidth), int(self.args.maxwidth))
            dimension_y = random.randint(int(self.args.minheight), int(self.args.maxheight))
            x = random.randint(1, int(self.args.width) - dimension_x - 1)
            y = random.randint(1, int(self.args.height) - dimension_y - 1)
            pos1 = Pos2D(x, y)
            pos2 = Pos2D(x + dimension_x, y + dimension_y)
            box = Box(pos1, pos2)                                                 #Création d'une pièce aléatoire dans le donjon qui ne se trouve pas sur les bords.
            if len(list_room) == 0:
                list_room.append(box)
            else:
                res = True
                for piece in list_room:
                    sep = SeparateRooms(piece, box)
                    if sep.separate_rooms() == False:                             #Si la pièce venant d'être créée est trop proche ou se trouve sur une autre pièce.
                        res = False
                if res == True:
                    list_room.append(box)
        for room in list_room:                                                    #Pour chaque pièce valide dans list_room, l'ajouter aux deux grilles.
            grid1.isolatebox(room)
            grid2.isolatebox(room)
        arbre1 = grid1.spanning_tree()                                            #Création de deux labyrinthe différent avec les mêmes pièces.
        arbre2 = grid2.spanning_tree()
        for room in list_room:
            pos1 = room.get_pos1()
            pos2 = room.get_pos2()
            list_pos = []                                                         #Création d'une liste qui va contenir les positions des bords d'une pièce.
            for i in range(pos1[1], pos2[1]):
                list_pos.append([Pos2D(i, pos1[0]), Pos2D(i, pos1[0]-1)])
            for i in range(pos1[1], pos2[1]):
                list_pos.append([Pos2D(i, pos2[0]-1), Pos2D(i, pos2[0])])
            for i in range(pos1[0], pos2[0]):
                list_pos.append([Pos2D(pos1[1], i), Pos2D(pos1[1]-1, i)])
            for i in range(pos1[0], pos2[0]):
                list_pos.append([Pos2D(pos2[1]-1, i), Pos2D(pos2[1], i)])
            for open in range(int(self.args.openings)):
                choose = random.choice(list_pos)                                 #Choisir une position aléatoire dans list_pos et supprimer un mur dans les deux grilles pour créer une ouverture.
                grid1.remove_wall(choose[0], choose[1])
                grid2.remove_wall(choose[0], choose[1])
                list_pos.remove(choose)
        donjon = Sum_tree(arbre1, arbre2, self.args.width, self.args.height)
        mon_donjon = donjon.Sum()                                                #Addition de deux arbres couvrants pour creer le donjon.
        start_position = Pos2D(random.randint(0, int(self.args.width)-1), random.randint(0, int(self.args.height)-1))    #Définir aléatoirement la position de départ.
        exit_position = start_position
        while exit_position == start_position:
            exit_position = Pos2D(random.randint(0, int(self.args.width)-1), random.randint(0, int(self.args.height)-1))    #Définir aléatoirement la position de sortie.
        list_bonus = []
        while len(list_bonus) != int(self.args.bonuses):
            bonus_position = Pos2D(random.randint(0, int(self.args.width)-1), random.randint(0, int(self.args.height)-1))    #Définir aléatoirement les positions des bonus.
            if bonus_position not in list_bonus and bonus_position != start_position and bonus_position != exit_position:
                list_bonus.append(bonus_position)
        list_ghosts = []
        while len(list_ghosts) != int(self.args.ghosts):
            ghost_position = Pos2D(random.randint(0, int(self.args.width)-1), random.randint(0, int(self.args.height)-1))    #Définir aléatoirement les positions des fantômes.
            if ghost_position not in list_ghosts and ghost_position not in list_bonus and ghost_position != start_position and ghost_position != exit_position:
                list_ghosts.append(ghost_position)
        dico_dungeon['start_position'] = start_position
        dico_dungeon['exit_position'] = exit_position
        dico_dungeon['bonuses'] = list_bonus
        dico_dungeon['ghosts'] = list_ghosts
        if self.args.hard == False:                                               #Si le mode hard est a False, mettre le donjon dans le dictionnaire.
            dico_dungeon['grid'] = mon_donjon
        else:                                                                     #Sinon mettre un des deux arbres couvrants (labyrinthe) dans le dictionnaire.
            dico_dungeon['grid'] = arbre2
        return dico_dungeon


class Sum_tree():
    """
    Class qui effectue la somme de deux arbres couvrants.
    """
    def __init__(self, arbre1, arbre2, width, height):
        self.arbre1 = arbre1
        self.arbre2 = arbre2
        self.width = width
        self.height = height

    def Sum(self):
        """
        Méthode qui effectue la somme et renvoie le resultat.
        """
        arbre1 = self.arbre1.get_grid()
        arbre2 = self.arbre2.get_grid()
        for i in range(int(self.height)):
            for j in range(int(self.width)):
                node1 = arbre1[i][j]                                  #Pour chaque Node() des deux arbres couvrants.
                node2 = arbre2[i][j]
                if (node1.get_up() == False and node2.get_up() == True) or (node1.get_up() == True and node2.get_up() == False):           #Si leur 'up' est différent, supprimer le mur d'en haut.
                    self.arbre1.remove_wall(Pos2D(j, i), Pos2D(j, i-1))
                if (node1.get_down() == False and node2.get_down() == True) or (node1.get_down() == True and node2.get_down() == False):   #Si leur 'down' est différent, supprimer le mur d'en bas.
                    self.arbre1.remove_wall(Pos2D(j, i), Pos2D(j, i+1))
                if (node1.get_right() == False and node2.get_right() == True) or (node1.get_right() == True and node2.get_right() == False):  #Si leur 'right' est different, supprimer le mur de droite.
                    self.arbre1.remove_wall(Pos2D(j, i), Pos2D(j+1, i))
                if (node1.get_left() == False and node2.get_left() == True) or (node1.get_left() == True and node2.get_left() == False):    #Si leur 'left' est différent, supprimer le mur de gauche.
                    self.arbre1.remove_wall(Pos2D(j, i), Pos2D(j-1, i))
        return self.arbre1


class SeparateRooms():
    """
    Classe qui permet de vérifier si deux pièces ne sont pas
    superposée et sont bien séparer de deux case entre elles.
    """
    def __init__(self, box1, box2):
        self.box1 = box1
        self.box2 = box2

    def separate_rooms(self):
        """
        Méthode qui renvoie True si les deux pièces ne sont pas
        l'un sur l'autre et False si les deux pièces se touche.
        """
        piece_1 = self.box1.get_pos1()
        piece_2 = self.box1.get_pos2()
        reel_piece1 = Pos2D(piece_1[1] - 2, piece_1[0] - 2)          #On augmente de deux dimensions la taille d'une des deux pièces.
        reel_piece2 = Pos2D(piece_2[1] + 2, piece_2[0] + 2)
        box1 = Box(reel_piece1, reel_piece2)
        list_pos1 = []                                               #Création d'une liste qui va contenir toute les positions contenu dans la première piéce.
        for i in range(box1.get_pos1()[0], box1.get_pos2()[0]):
            for j in range(box1.get_pos1()[1], box1.get_pos2()[1]):
                list_pos1.append((i, j))
        list_pos2 = []                                               #Création d'une liste qui va contenir toute les positions contenu dans la deuxième piéce.
        for i in range(self.box2.get_pos1()[0], self.box2.get_pos2()[0]):
            for j in range(self.box2.get_pos1()[1], self.box2.get_pos2()[1]):
                list_pos2.append((i, j))
        for pos in list_pos1:
            if pos in list_pos2:                                     #Si les deux pièces ont une position en commun.
                return False
        return True
