from src.environment.board import letter_of
from src.environment.snake import MOVES


# Regarde en ligne droite depuis la tête, dans une direction, jusqu'au mur
# Renvoie les lettres vues, de la case collée à la tête jusqu'au W compris
def look_in_direction(board, action):
    row_step, column_step = MOVES[action]
    row, column = board["snake"][0]
    seen = []
    while True:
        # on avance d'une case dans la direction
        row = row + row_step
        column = column + column_step
        letter = letter_of(board, (row, column))
        seen.append(letter)
        # le mur arrête la vue
        if letter == "W":
            print(f"seen {action} : {seen}")
            return seen


# La vision du serpent : ce qu'il voit dans les 4 directions (EXIGÉ)
def get_vision(board):
    vision = {}
    for action in MOVES:
        vision[action] = look_in_direction(board, action)
    return vision
