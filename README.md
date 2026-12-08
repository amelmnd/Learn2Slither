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

| Fichier | Rôle | État |
| --- | --- | --- |
| `board.py` | le plateau (environnement) : serpent, pommes, règles | à venir |
| `interpreter.py` | la vision du serpent, l'état, les récompenses | à venir |
| `agent.py` | le cerveau : la Q-table, le choix de l'action, l'apprentissage | à venir |
| `display.py` | la fenêtre graphique | à venir |
| `snake` | le lanceur, avec les options de la ligne de commande | à venir |
| `models/` | les modèles entraînés | à venir |

## Avancement

- [x] Étape 1 : préparer le dossier
- [ ] Étape 2 : le plateau
- [ ] Étape 3 : la vision
- [ ] Étape 4 : l'état et les récompenses
- [ ] Étape 5 : la Q-table
- [ ] Étape 6 : une session, puis plusieurs
- [ ] Étape 7 : sauvegarder, charger, jouer sans apprendre
- [ ] Étape 8 : la fenêtre
- [ ] Étape 9 : entraîner les modèles
- [ ] Étape 10 : tester tout l'obligatoire
- [ ] Bonus : taille du plateau, serpent plus long, interface

## Norme

```bash
python3 -m flake8
```
