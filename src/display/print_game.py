from src.environment.board import letter_of

# Couleurs du terminal pour chaque lettre (codes ANSI)
COLORS = {
    "W": "\033[90m",
    "0": "\033[90m",
    "H": "\033[95m",
    "S": "\033[96m",
    "G": "\033[92m",
    "R": "\033[91m",
}
# Code qui remet la couleur normale après la lettre
RESET_COLOR = "\033[0m"


# Donne la lettre en couleur si elle en a une, sinon la lettre telle quelle
def colored(letter):
    if letter in COLORS:
        return COLORS[letter] + letter + RESET_COLOR
    return letter


# Affiche le plateau : une ligne de W en haut et en bas, un W sur les côtés
def print_board(board):
    # crée le mur du dessus
    wall = colored("W") * (board["size"] + 2)
    # affiche le mur du dessus
    print(wall)
    # pour chaque ligne du plateau
    for row in range(board["size"]):
        # commence la ligne par un W, le mur de gauche
        line = colored("W")
        # pour chaque colonne de la ligne
        for column in range(board["size"]):
            # demande à letter_of ce qu'il y a sur la case
            # et ajoute la lettre en couleur à la ligne
            letter = letter_of(board, (row, column))
            line += colored(letter)
        # affiche toute la ligne en ajoutant le mur de droite
        print(line + colored("W"))
    # affiche le mur du dessous (le même que celui du dessus)
    print(wall)


# Affiche l'aide : les touches et ce que veulent dire les lettres
def print_help():
    print("Keys: w = up, a = left, s = down, d = right (or arrows)")
    print("      h = help, x = quit")
    print("Board: W = wall, H = head, S = snake body,")
    print("       G = green apple, R = red apple, 0 = empty")
