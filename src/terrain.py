import carte
import ressources

COUT_ROCHER = {'or': 30}

def compter_rocher(village): # Compte le nombre de rochers sur la carte.
    nb_rochers = 0
    for ligne in village['carte']:
        for case in ligne:
            if case == carte.ROCHER:
                nb_rochers += 1
    return nb_rochers

def verifier_rocher(village, x, y): # Vérifie si il y a un rocher à la coordonnée (x, y).
    rocher_present = False
    if carte.coordonnees_valide(village['carte'], x, y) and village['carte'][x][y] == carte.ROCHER:
        rocher_present = True
    return rocher_present

def retirer_rocher(village, x, y): # Retire le rocher, s'il est présent, à la coordonnée (x, y).
    if not verifier_rocher(village, x, y):
        return False, "Aucun rocher n'est présent sur cette case."
    elif not ressources.payer(village, COUT_ROCHER):
        return False, "Ressources insuffisantes."
    else:
        village['carte'][x][y] = carte.VIDE
        return True, "Rocher retiré !"