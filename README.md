# Learn2Slither

Projet 42 (spécialité IA) : un serpent qui apprend tout seul à jouer à Snake, par **apprentissage par renforcement** (Q-learning).

Le serpent joue sur un plateau 10 × 10, avec 2 pommes vertes (+1 case) et 1 pomme rouge (−1 case). Il ne voit que dans les 4 directions depuis sa tête. À force de parties, il apprend à manger les vertes, éviter les rouges et ne pas mourir.

## Installation

```bash
pip install --user -r requirements.txt
pip install --user flake8
```

Vérifier :

```bash
python3 -c "import pygame"
python3 -m flake8 --version
```

## Organisation du projet

```
Learn2Slither/
├── snake                ← lance le projet : ./snake
├── models/              ← les modèles entraînés
└── src/
    ├── config.py        ← les réglages : taille du plateau, taille d'une case
    ├── game.py          ← la partie : relie toutes les parties
    ├── environment/     ← partie 1 du sujet : le plateau et ses règles
    │   ├── board.py     ← le plateau : taille, cases, murs
    │   ├── snake.py     ← le serpent : ses 4 mouvements, sa place de départ
    │   └── apples.py    ← les pommes : 2 vertes, 1 rouge, au hasard
    ├── interpreter/     ← partie 2 : ce que voit le serpent
    │   ├── vision.py    ← la vision dans les 4 directions
    │   ├── state.py     ← l'état : la vision résumée en 12 chiffres
    │   └── rewards.py   ← les récompenses
    ├── agent/           ← partie 3 : le cerveau (à venir)
    └── display/         ← l'affichage
        ├── print_game.py ← le terminal, en couleurs
        └── screen.py    ← l'écran (pygame)
```

Chaque dossier de `src/` correspond à une partie du schéma du sujet.

## Avancement

- [x] Étape 1 : préparer le dossier
- [x] Étape 2 : le plateau et le serpent
- [ ] Étape 3 : la vision
- [x] Étape 4 : l'état et les récompenses
- [ ] Étape 5 : la Q-table
- [ ] Étape 6 : une session, puis plusieurs
- [ ] Étape 7 : sauvegarder, charger, jouer sans apprendre
- [ ] Étape 8 : la fenêtre
- [ ] Étape 9 : entraîner les modèles
- [ ] Étape 10 : tester tout l'obligatoire
- [ ] Bonus : taille du plateau, serpent plus long, interface

## Norme

```bash
python3 -m flake8 snake src
```
