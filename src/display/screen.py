import pygame

from src.environment.board import letter_of
from src.config import CELL_SIZE, GAME_OVER_DELAY

# Couleur de chaque lettre dans la fenêtre (rouge, vert, bleu de 0 à 255)
WINDOW_COLORS = {
    "W": (120, 120, 120),
    "0": (30, 30, 30),
    "H": (0, 0, 200),
    "S": (60, 120, 255),
    "G": (0, 200, 0),
    "R": (220, 0, 0),
}


# Ouvre la fenêtre, assez grande pour le plateau et ses murs
def open_window(board):
    pygame.init()
    # le plateau + 1 case de mur de chaque côté
    side = (board["size"] + 2) * CELL_SIZE
    window = pygame.display.set_mode((side, side))
    pygame.display.set_caption("Learn2Slither")
    return window


# Dessine le plateau dans la fenêtre : un carré de couleur par case
def draw_board(window, board):
    # on peint toute la fenêtre en gris : ce qui reste visible = le mur
    window.fill(WINDOW_COLORS["W"])
    for row in range(board["size"]):
        for column in range(board["size"]):
            letter = letter_of(board, (row, column))
            # + 1 : on décale d'une case pour laisser la place du mur
            x = (column + 1) * CELL_SIZE
            y = (row + 1) * CELL_SIZE
            # - 1 : un trait sombre entre les cases, pour voir la grille
            square = (x, y, CELL_SIZE - 1, CELL_SIZE - 1)
            pygame.draw.rect(window, WINDOW_COLORS[letter], square)
    # montre à l'écran ce qu'on vient de dessiner
    pygame.display.flip()


# Les touches de la fenêtre et l'action qui va avec : flèches et w a s d
WINDOW_KEYS = {
    pygame.K_UP: "UP",
    pygame.K_LEFT: "LEFT",
    pygame.K_DOWN: "DOWN",
    pygame.K_RIGHT: "RIGHT",
    pygame.K_w: "UP",
    pygame.K_a: "LEFT",
    pygame.K_s: "DOWN",
    pygame.K_d: "RIGHT",
}


# Attend une touche dans la fenêtre et renvoie l'action, ou "QUIT"
# si on ferme la fenêtre (croix ou touche Échap)
def wait_for_action():
    while True:
        # attend le prochain événement : clic, touche...
        event = pygame.event.wait()
        if event.type == pygame.QUIT:
            return "QUIT"
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                return "QUIT"
            if event.key in WINDOW_KEYS:
                return WINDOW_KEYS[event.key]


# Écrit « Game over » au milieu de la fenêtre, puis attend un peu
def show_game_over(window):
    font = pygame.font.SysFont(None, 60)
    text = font.render("Game over", True, (255, 255, 255))
    # place le texte au centre de la fenêtre
    text_place = text.get_rect(center=window.get_rect().center)
    window.blit(text, text_place)
    pygame.display.flip()
    pygame.time.wait(GAME_OVER_DELAY)


# Ferme la fenêtre proprement
def close_window():
    pygame.quit()
