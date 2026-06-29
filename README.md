# Dungeon Crawler — INFO F-106 (Projet 2)

Jeu de donjon en mode texte jouable dans le terminal, développé en Python dans le cadre du cours **INFO F-106** à l'ULB (1ère année de bachelier). Le donjon est généré de manière procédurale à chaque partie.

> Projet de BA1 — niveau débutant en programmation.

---

## Aperçu

Le joueur (`X`) doit trouver la sortie (`#`) d'un donjon généré aléatoirement, avec une torche dont la portée diminue au fil du temps. Des bonus (`@`) permettent de recharger la torche, et des fantômes (`G`) peuvent se déplacer dans le donjon pour vous bloquer.

```
┌───┬───┬───┬───┬───┬───┬───┬───┬───┐
│                           │       │
├───┘   ┌───┘   ┌───┐   ┌───┘   ┌───┤
│       │       │   │           │   │
│   ┌───┘   X   │   └───┤   @   │   │
│   │                   │           │
├───┘   ┌───────┘   ┌───┘   ┌───┴───┤
│       │                           │
│   #   └───┐   ┌───┘   ┌───┘       │
│           │   │       │           │
└───────────┴───┴───────┴───────────┘
```

---

## Fonctionnalités

- **Génération procédurale** du donjon par fusion de deux arbres couvrants (parcours en profondeur)
- **Pièces** placées aléatoirement, séparées d'au moins deux cases
- **Torche** avec rayon de vision limité qui se réduit au fil des déplacements
- **Bonus** qui augmentent le rayon de vision
- **Fantômes** se déplaçant aléatoirement, avec ou sans la capacité de traverser les murs
- **Mode difficile** (`--hard`) : donjon remplacé par un pur labyrinthe (arbre couvrant seul)
- Affichage en caractères Unicode (╔ ╗ ╚ ╝ ─ │ ┼ …)

---

## Prérequis

- Python 3.x (aucune bibliothèque externe requise)

---

## Lancement

```bash
python main.py <largeur> <hauteur> [options]
```

### Arguments obligatoires

| Argument  | Description                    |
|-----------|--------------------------------|
| `width`   | Largeur du donjon (en cases)   |
| `height`  | Hauteur du donjon (en cases)   |

### Options

| Option             | Défaut | Description                                              |
|--------------------|--------|----------------------------------------------------------|
| `--rooms`          | `5`    | Nombre de pièces dans le donjon                          |
| `--seed`           | —      | Graine aléatoire (reproductibilité)                      |
| `--minwidth`       | `4`    | Largeur minimale d'une pièce                             |
| `--maxwidth`       | `8`    | Largeur maximale d'une pièce                             |
| `--minheight`      | `4`    | Hauteur minimale d'une pièce                             |
| `--maxheight`      | `8`    | Hauteur maximale d'une pièce                             |
| `--openings`       | `2`    | Nombre d'ouvertures par pièce vers le couloir            |
| `--hard`           | —      | Active le mode difficile (pur labyrinthe)                |
| `--view-radius`    | `6`    | Rayon de vision initial de la torche                     |
| `--bonuses`        | `2`    | Nombre de bonus présents dans le donjon                  |
| `--bonus-radius`   | `3`    | Gain de rayon de vision par bonus collecté               |
| `--torch-delay`    | `7`    | Nombre de déplacements avant que la torche perde 1-2 de rayon |
| `--ghosts`         | `0`    | Nombre de fantômes                                       |
| `--ghosts-delay`   | `2`    | Fréquence de déplacement des fantômes (en tours)         |
| `--ghosts-walls`   | —      | Les fantômes peuvent traverser les murs                  |

### Exemples

```bash
# Partie simple : donjon 30×20 avec 5 pièces
python main.py 30 20

# Avec fantômes et mode difficile
python main.py 40 25 --rooms 7 --ghosts 3 --hard

# Graine fixe pour rejouer exactement la même partie
python main.py 30 20 --seed 42
```

---

## Contrôles

| Touche | Action       |
|--------|--------------|
| `z`    | Monter       |
| `s`    | Descendre    |
| `q`    | Gauche       |
| `d`    | Droite       |

Puis appuyer sur **Entrée** pour valider le déplacement.

---

## Structure du projet

```
.
├── main.py         # Point d'entrée, boucle de jeu
├── generation.py   # Génération procédurale du donjon
├── grid.py         # Grille et algorithme de spanning tree
├── renderer.py     # Affichage du donjon dans le terminal
├── player.py       # Déplacements du joueur et des fantômes
├── box.py          # Rectangle représentant une pièce
└── pos2d.py        # Coordonnées 2D
```

---

## Conditions de fin de partie

- **Victoire** : le joueur atteint la case de sortie `#`
- **Défaite (torche)** : le rayon de vision tombe à 0
- **Défaite (fantôme)** : un fantôme occupe la même case que le joueur

---

## Auteur

**Bilal El Yahyaoui**
