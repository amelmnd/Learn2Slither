from src.board import new_board
from src.snake import place_snake, move_snake
from src.apples import place_apples
from src.print_game import print_board, print_help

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
def start_game(size=10):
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
