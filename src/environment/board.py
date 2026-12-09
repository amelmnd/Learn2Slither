import random


# Crée le plateau vide de la taille demandée
def new_board(size):
    board = {
        "size": size,
        "snake": [],
        "green_apples": [],
        "red_apple": None,
        "game_over": False,
    }
    return board


# Dit si une case (ligne, colonne) est dans le plateau (True) ou dans le mur
def is_inside(board, cell):
    row, column = cell
    size = board["size"]
    # ligne trop haute (moins de 0) ou trop basse (size ou plus) : mur
    if row < 0 or row >= size:
        return False
    # colonne trop à gauche (moins de 0) ou trop à droite (size ou plus) : mur
    if column < 0 or column >= size:
        return False
    return True


# Donne une case libre au hasard : ni serpent, ni pomme
# Renvoie None si le plateau est plein (sinon random.choice plante)
def find_empty_cell(board):
    taken = board["snake"] + board["green_apples"] + [board["red_apple"]]
    empty_cells = []
    for row in range(board["size"]):
        for column in range(board["size"]):
            if (row, column) not in taken:
                empty_cells.append((row, column))
    if len(empty_cells) == 0:
        return None
    return random.choice(empty_cells)


# Dit ce qu'il y a sur une case : W = mur, H = tête, S = corps,
# G = pomme verte, R = pomme rouge, 0 = vide
def letter_of(board, cell):
    snake = board["snake"]
    if not is_inside(board, cell):
        return "W"
    # la tête n'existe que si le serpent a au moins une case
    if len(snake) > 0 and cell == snake[0]:
        return "H"
    if cell in snake:
        return "S"
    if cell in board["green_apples"]:
        return "G"
    if cell == board["red_apple"]:
        return "R"
    return "0"
