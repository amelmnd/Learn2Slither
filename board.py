import random

# Les 4 actions et leur décalage (ligne, colonne)
MOVES = {
    "UP": (-1, 0),
    "LEFT": (0, -1),
    "DOWN": (1, 0),
    "RIGHT": (0, 1),
}

# Couleurs du terminal pour chaque lettre (codes ANSI)
COLORS = {
    "H": "\033[94m",
    "S": "\033[34m",
}
# Code qui remet la couleur normale après la lettre
RESET_COLOR = "\033[0m"


# Crée le plateau : taille 10 par défaut (EXIGÉ), réglable (bonus 3)
def new_board(size=10):
    board = {
        "size": size,
        "snake": [],
        "green_apples": [],
        "red_apple": None,
        "game_over": False,
    }
    board["snake"] = place_snake(board)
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


# Place le serpent : 3 cases collées, au hasard, dans le plateau (EXIGÉ)
def place_snake(board):
    size = board["size"]
    while True:
        # la tête : une case au hasard
        head_row = random.randint(0, size - 1)
        head_column = random.randint(0, size - 1)
        head = (head_row, head_column)
        # le corps part de la tête dans une direction au hasard
        direction = random.choice(["UP", "LEFT", "DOWN", "RIGHT"])
        row_step, column_step = MOVES[direction]
        body = (head_row + row_step, head_column + column_step)
        tail = (head_row + 2 * row_step, head_column + 2 * column_step)
        # si la queue est dans le plateau, le corps aussi : on garde
        # sinon, on recommence avec une autre tête
        if is_inside(board, tail):
            return [head, body, tail]


# Donne la lettre d'une case : W = mur, H = tête, S = corps, 0 = vide
def letter_of(board, cell):
    if not is_inside(board, cell):
        return "W"
    if cell == board["snake"][0]:
        return "H"
    if cell in board["snake"]:
        return "S"
    return "0"


# Donne la lettre en couleur si elle en a une, sinon la lettre telle quelle
def colored(letter):
    if letter in COLORS:
        return COLORS[letter] + letter + RESET_COLOR
    return letter


# Affiche le plateau : une ligne de W en haut et en bas, un W sur les côtés
def print_board(board):
    # crée le mur du dessus
    wall = "W" * (board["size"] + 2)
    # affiche le mur du dessus
    print(wall)
    # pour chaque ligne du plateau
    for row in range(board["size"]):
        # commence la ligne par un W, le mur de gauche
        line = "W"
        # pour chaque colonne de la ligne
        for column in range(board["size"]):
            # demande à letter_of ce qu'il y a sur la case
            # et ajoute la lettre en couleur à la ligne
            letter = letter_of(board, (row, column))
            line += colored(letter)
        # affiche toute la ligne en ajoutant le mur de droite
        print(line + "W")
    # affiche le mur du dessous (le même que celui du dessus)
    print(wall)


# Lance le test : crée un plateau et l'affiche
def main():
    # on crée un plateau avec le serpent
    board = new_board()
    # on affiche le plateau
    print_board(board)


if __name__ == "__main__":
    main()
