import random

from src.environment.board import is_inside
from src.environment.apples import replace_green_apple, replace_red_apple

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


# Fait avancer le serpent d'une case dans la direction choisie,
# avec le mur, le corps et les pommes
def move_snake(board, action):
    snake = board["snake"]
    # 1. on calcule la case où va la tête
    row_step, column_step = MOVES[action]
    head_row, head_column = snake[0]
    new_head = (head_row + row_step, head_column + column_step)

    # 2. mur : la nouvelle tête sort du plateau, game over
    if not is_inside(board, new_head):
        board["game_over"] = True
        return "wall"

    # 3. corps : la nouvelle tête tombe sur le serpent, game over
    if new_head in snake:
        board["game_over"] = True
        return "body"

    # 4. pomme verte : tête devant, on garde la queue (+1 case)
    if new_head in board["green_apples"]:
        snake.insert(0, new_head)
        replace_green_apple(board, new_head)
        return "green"

    # 5. pomme rouge : tête devant, on enlève 2 fois la queue (-1 case)
    if new_head == board["red_apple"]:
        snake.insert(0, new_head)
        snake.pop()
        snake.pop()
        # plus aucune case : game over
        if len(snake) == 0:
            board["game_over"] = True
            return "empty"
        replace_red_apple(board)
        return "red"

    # 6. case vide : tête devant, on enlève 1 fois la queue (même longueur)
    snake.insert(0, new_head)
    snake.pop()
    return "nothing"
