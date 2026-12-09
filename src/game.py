from src.config import BOARD_SIZE, MIN_BOARD_SIZE
from src.environment.board import new_board
from src.environment.snake import place_snake, move_snake
from src.environment.apples import place_apples
from src.display.print_game import print_board, print_help
from src.display.screen import (
    open_window, draw_board, wait_for_action, show_game_over, close_window
)

# Les touches du clavier et l'action qui va avec : w a s d (QWERTY)
# et les flèches (le terminal envoie un code spécial pour chaque flèche)
KEYS = {
    "w": "UP",
    "a": "LEFT",
    "s": "DOWN",
    "d": "RIGHT",
    "\033[A": "UP",
    "\033[D": "LEFT",
    "\033[B": "DOWN",
    "\033[C": "RIGHT",
}


# Prépare une partie : le plateau vide, puis le serpent, puis les pommes
def start_game(size=BOARD_SIZE):
    # trop petit : le serpent ne rentre pas, on arrête avec un message clair
    if size < MIN_BOARD_SIZE:
        raise ValueError(f"board size must be at least {MIN_BOARD_SIZE}")
    board = new_board(size)
    board["snake"] = place_snake(board)
    place_apples(board)
    return board


# Test à la main : l'aide, le plateau, puis on bouge le serpent au clavier
def play_with_keyboard(board):
    print_help()
    print_board(board)
    while True:
        key = input("w a s d or arrows = move, h = help, x = quit: ")
        if key == "h":
            print_help()
            continue
        if key == "x":
            break
        if key not in KEYS:
            print("Unknown key, type h for help")
            continue
        what_happened = move_snake(board, KEYS[key])
        print_board(board)
        print(what_happened, "| length:", len(board["snake"]))
        if board["game_over"]:
            print("Game over")
            break


# Joue dans la fenêtre : flèches ou w a s d pour bouger, Échap pour quitter
# Le plateau s'affiche aussi dans le terminal à chaque coup
def play_in_window(board):
    window = open_window(board)
    draw_board(window, board)
    print_board(board)
    while True:
        action = wait_for_action()
        if action == "QUIT":
            break
        what_happened = move_snake(board, action)
        draw_board(window, board)
        print_board(board)
        print(what_happened, "| length:", len(board["snake"]))
        if board["game_over"]:
            print("Game over")
            show_game_over(window)
            break
    close_window()
