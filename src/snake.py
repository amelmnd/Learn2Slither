import random

from src.board import is_inside

# Les 4 actions et leur décalage (ligne, colonne)
MOVES = {
    "UP": (-1, 0),
    "LEFT": (0, -1),
    "DOWN": (1, 0),
    "RIGHT": (0, 1),
}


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


# Fait avancer le serpent d'une case dans la direction choisie
# (pour l'instant sans mur, sans corps, sans pomme)
def move_snake(board, action):
    snake = board["snake"]
    # le décalage de l'action, par exemple (-1, 0) pour UP
    row_step, column_step = MOVES[action]
    head_row, head_column = snake[0]
    new_head = (head_row + row_step, head_column + column_step)
    # la nouvelle tête devant, le bout de la queue enlevé
    snake.insert(0, new_head)
    snake.pop()
    return "nothing"
