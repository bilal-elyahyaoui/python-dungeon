"""
Nom : El Yahyaoui
Prénom : Bilal
Matricule : 000539616
"""

import argparse
from generation import DungeonGenerator
from player import Player
from player import Ghost
from renderer import Renderer


def main():
    """
    Fonction qui permet le bon déroulement du programme.
    """
    parser = argparse.ArgumentParser()
    parser.add_argument('width')
    parser.add_argument('height')
    parser.add_argument('--rooms', default="5")
    parser.add_argument('--seed', default=None)
    parser.add_argument('--minwidth', default="4")
    parser.add_argument('--maxwidth', default="8")
    parser.add_argument('--minheight', default="4")
    parser.add_argument('--maxheight', default="8")
    parser.add_argument('--openings', default="2")
    parser.add_argument('--hard', default=False)
    parser.add_argument('--view-radius', default="6")
    parser.add_argument('--bonuses', default="2")
    parser.add_argument('--bonus-radius', default="3")
    parser.add_argument('--torch-delay', default="7")
    parser.add_argument('--ghosts', default="0")
    parser.add_argument('--ghosts-delay', default="2")
    parser.add_argument('--ghosts-walls', default=True)
    args = parser.parse_args()
    create = DungeonGenerator(args)
    dico_donjon = create.generate()                                     #Génération de la grille avec les positions du personnage, de la sortie, des bonus et des fantômes.
    grid = dico_donjon['grid']
    start_position = dico_donjon['start_position']
    exit_position = dico_donjon['exit_position']
    list_bonuses = dico_donjon['bonuses']
    list_ghosts = dico_donjon['ghosts']
    play = Player(grid.get_grid())                                      #Création de l'objet personnage.
    ghosts = Ghost(grid.get_grid())                                     #Création de l'objet fantôme.
    view_radius = int(args.view_radius)
    delay_player = 0
    delay_ghost = 0
    while start_position != exit_position and view_radius != 0 and start_position not in list_ghosts:     #Tant que le personnage n'a pas atteind la sortie ou que la torche ne s'est pas atteind ou qu'un fantômes touche le personnage.
        delay_ghost += 1
        current = start_position                                        #Sauvegarde de la positon courante du personnage.
        renderer = Renderer(grid, view_radius, start_position, exit_position, list_bonuses, list_ghosts)
        renderer.affiche()                                              #Affichage du donjon en output pour que l'on puisse jouer.
        choice = input()                                                #Demande au joueur qu'elle mouvement doit effectuer le personnage.
        start_position = play.move(start_position, choice)              #Récuperation de la position suivante du personnage.
        if start_position == None:                                      #Si le déplacement fait en sorte que le personnage traverse un mur ou sort du donjon, on récupère la position courante.
            start_position = current
        else:
            delay_player += 1
        if delay_ghost % int(args.ghosts_delay) == 0:                   #Après un certain nombre de déplacement du personnage, les fantômes peuvent effectuer un déplacement.
            list_ghosts = ghosts.movement(list_ghosts, args.ghosts_walls)
            delay_ghost = 0
        if start_position in list_bonuses:                              #Si le personnage atteind un bonus, sa torche permet une plus grande visibilité.
            view_radius += int(args.bonus_radius)
            list_bonuses.remove(start_position)                         #Suppression du bonus dans le donjon après utilisation.
        if delay_player % int(args.torch_delay) == 0 and start_position != None:    #Après un certain nombre de déplacement du personnage, la torche perd de la visibilité.
            delay_player = 0
            if view_radius % 2 == 0:
                view_radius -= 1
            elif view_radius == 1:
                view_radius -= 1
            else:
                view_radius -= 2
    if start_position == exit_position:
        print("Vous avez atteind la sortie, félicitation :)")
    if view_radius == 0:
        print("Votre torche vient de s'éteindre, c'est perdu :(")
    if start_position in list_ghosts:
        print("Un fantôme vient de vous attaquer, c'est dommage :(")





if __name__ == '__main__':                                               #Instruction qui fait intervenir la fonction principale du programme.
   main()
