# La note donnée après chaque coup (EXIGÉ ; les valeurs sont un Choix)
REWARDS = {
    "green": 10,
    "red": -10,
    "nothing": -1,
    "wall": -100,
    "body": -100,
    "empty": -100,
}


# Transforme ce qui vient d'arriver (le mot renvoyé par move_snake) en nombre
def get_reward(what_happened):
    return REWARDS[what_happened]
