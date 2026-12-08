import random

MOVES = {
    "UP": (-1, 0),
    "LEFT": (0, -1),
    "DOWN": (1, 0),
    "RIGHT": (0, 1),
}


def new_board(size=10):
    board = {
        "size": size,
        "snake": [],
        "green_apples": [],
        "red_apple": None,
        "game_over": False,
    }
    board["snake"] = place_snake(board)
    board["green_apples"].append(find_empty_cell(board))
    board["green_apples"].append(find_empty_cell(board))
    board["red_apple"] = find_empty_cell(board)
    return board


def is_inside(board, cell):
    row, column = cell
    size = board["size"]
    return 0 <= row < size and 0 <= column < size


def place_snake(board):
    size = board["size"]
    while True:
        row = random.randrange(size)
        column = random.randrange(size)
        row_change, column_change = random.choice(list(MOVES.values()))
        snake = [
            (row, column),
            (row - row_change, column - column_change),
            (row - 2 * row_change, column - 2 * column_change),
        ]
        tail = snake[2]
        if is_inside(board, tail):
            return snake


def find_empty_cell(board):
    taken = board["snake"] + board["green_apples"] + [board["red_apple"]]
    empty_cells = []
    for row in range(board["size"]):
        for column in range(board["size"]):
            if (row, column) not in taken:
                empty_cells.append((row, column))
    if not empty_cells:
        return None
    return random.choice(empty_cells)


def move_snake(board, action):
    snake = board["snake"]
    row_change, column_change = MOVES[action]
    row, column = snake[0]
    new_head = (row + row_change, column + column_change)

    if not is_inside(board, new_head):
        board["game_over"] = True
        return "wall"
    if new_head in snake[:-1]:
        board["game_over"] = True
        return "body"

    snake.insert(0, new_head)
    if new_head in board["green_apples"]:
        board["green_apples"].remove(new_head)
        board["green_apples"].append(find_empty_cell(board))
        return "green"

    snake.pop()
    if new_head == board["red_apple"]:
        snake.pop()
        if not snake:
            board["game_over"] = True
            return "empty"
        board["red_apple"] = find_empty_cell(board)
        return "red"
    return "nothing"


def letter_of(board, cell):
    if not is_inside(board, cell):
        return "W"
    if board["snake"] and cell == board["snake"][0]:
        return "H"
    if cell in board["snake"]:
        return "S"
    if cell in board["green_apples"]:
        return "G"
    if cell == board["red_apple"]:
        return "R"
    return "0"


COLORS = {
    "W": "\033[90m",
    "H": "\033[94m",
    "S": "\033[34m",
    "G": "\033[92m",
    "R": "\033[91m",
    "0": "\033[37m",
}
RESET_COLOR = "\033[0m"


def colored(letter):
    return COLORS[letter] + letter + RESET_COLOR


def print_board(board):
    for row in range(-1, board["size"] + 1):
        line = ""
        for column in range(-1, board["size"] + 1):
            line += colored(letter_of(board, (row, column)))
        print(line)


def main():
    keys = {"z": "UP", "q": "LEFT", "s": "DOWN", "d": "RIGHT"}
    board = new_board()
    print_board(board)
    try:
        while not board["game_over"]:
            key = input("z q s d (x = stop) : ")
            if key == "x":
                break
            if key not in keys:
                continue
            what_happened = move_snake(board, keys[key])
            print_board(board)
            print(what_happened, "| length :", len(board["snake"]))
        print("Game over")
    except (EOFError, KeyboardInterrupt):
        print()


if __name__ == "__main__":
    main()
