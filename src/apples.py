from src.board import find_empty_cell


# Pose les pommes au hasard sur des cases libres : 2 vertes, 1 rouge (EXIGÉ)
def place_apples(board):
    board["green_apples"].append(find_empty_cell(board))
    board["green_apples"].append(find_empty_cell(board))
    board["red_apple"] = find_empty_cell(board)


# Remplace une pomme verte mangée par une nouvelle, sur une case libre
def replace_green_apple(board, eaten_apple):
    board["green_apples"].remove(eaten_apple)
    board["green_apples"].append(find_empty_cell(board))


# Remplace la pomme rouge mangée par une nouvelle, sur une case libre
def replace_red_apple(board):
    board["red_apple"] = find_empty_cell(board)
