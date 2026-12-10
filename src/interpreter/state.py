from src.environment.snake import MOVES


# Danger : un mur ou le corps sur la case collée à la tête ? 1 = oui, 0 = non
def is_danger_next(seen):
    first_cell = seen[0]
    if first_cell == "W" or first_cell == "S":
        return "1"
    return "0"


# Verte : une pomme verte quelque part dans cette direction ? 1 = oui
def is_green_visible(seen):
    if "G" in seen:
        return "1"
    return "0"


# Rouge : une pomme rouge sur la case collée à la tête ? 1 = oui
def is_red_next(seen):
    first_cell = seen[0]
    if first_cell == "R":
        return "1"
    return "0"


# L'état : pour chaque direction, danger + verte + rouge, collés en 12 chiffres
# C'est la seule chose que l'agent recevra (EXIGÉ : rien d'autre du plateau)
def get_state(vision):
    state = ""
    for action in MOVES:
        seen = vision[action]
        state = state + is_danger_next(seen)
        state = state + is_green_visible(seen)
        state = state + is_red_next(seen)
    return state
