from src.board import new_board
from src.snake import place_snake
from src.apples import place_apples


# Prépare une partie : le plateau vide, puis le serpent, puis les pommes
def start_game(size=10):
    board = new_board(size)
    board["snake"] = place_snake(board)
    place_apples(board)
    return board
