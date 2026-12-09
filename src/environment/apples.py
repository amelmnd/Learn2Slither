from src.environment.board import find_empty_cell


# Ajoute une pomme verte sur une case libre, s'il en reste une
def add_green_apple(board):
    new_apple = find_empty_cell(board)
    if new_apple is not None:
        board["green_apples"].append(new_apple)


# Pose les pommes au hasard sur des cases libres : 2 vertes, 1 rouge (EXIGÉ)
def place_apples(board):
    add_green_apple(board)
    add_green_apple(board)
    board["red_apple"] = find_empty_cell(board)


# Remplace une pomme verte mangée par une nouvelle, sur une case libre
def replace_green_apple(board, eaten_apple):
    board["green_apples"].remove(eaten_apple)
    add_green_apple(board)


# Remplace la pomme rouge mangée par une nouvelle, sur une case libre
# (None si le plateau est plein : il n'y a plus de rouge)
def replace_red_apple(board):
    board["red_apple"] = find_empty_cell(board)
