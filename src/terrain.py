import carte
import ressources

COUT_ROCHER = {'or': 30}

def compter_rocher(village): # Compte le nombre de rochers sur la carte.
    total = 0
    for ligne in village['carte']:
        for case in village['carte']:
            if case == carte.ROCHER:
                total += 1
    return total

def est_rocher(village, x, y): # Vérifie si la case de coordonnées (x, y) est un rocher ou non.
    res = False
    if carte.coordonnees_valide(village['carte'], x, y) and village['carte'][x][y] == carte.ROCHER:
        res = True
    return res

def retirer_rocher(village, x, y): # Retire un rocher présent aux coordonnées (x, y) sur la carte du village.
    if not est_rocher(village, x, y):
        return False, "Aucun rocher n'est présent sur cette case."
    elif not ressources.payer_village(village, COUT_ROCHER):
        return False, "Ressources insuffisantes."
    else:
        village['carte'][x][y] = carte.VIDE
        return True, "Rocher retiré !"