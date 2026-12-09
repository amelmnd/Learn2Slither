from src.board import find_empty_cell


# Pose les pommes au hasard sur des cases libres : 2 vertes, 1 rouge (EXIGÉ)
def place_apples(board):
    board["green_apples"].append(find_empty_cell(board))
    board["green_apples"].append(find_empty_cell(board))
    board["red_apple"] = find_empty_cell(board)
