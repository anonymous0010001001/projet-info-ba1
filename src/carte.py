import random

VIDE = '.'
ROCHER = '#'

def creer_carte(lignes, colonnes): # Crée une matrice "carte" de 8 lignes par 10 colonnes avec des éléments VIDE à chaque case
    carte = []
    for _ in range(lignes):
        carte.append([VIDE] * colonnes)
    return carte

def coordonnees_valide(carte, x, y): # Vérifier si les coordonnées indiquées par l'utilisateur se trouvent dans la carte
    return 0 <= x < len(carte) and 0 <= y < len(carte[x])

def case_vide(carte, x, y): # Vérifier si les coordonnées indiquées par le joueur pointent une case vide
    return coordonnees_valide(carte, x, y) and carte[x][y] == VIDE

def compte_cases_vides(carte): # Renvoie une liste de tuples avec les coordonnées de chaque case vide de la carte
    nb_cases_vides = []
    for x in range(len(carte)):
        for y in range(len(carte[x])):
            if case_vide(carte, x, y):
                nb_cases_vides.append((x, y))
    return nb_cases_vides

def placer_rocher_aleatoire(carte): # Place un rocher aléatoire sur une case vide de la carte et renvoie ses coordonnées
    libres = compte_cases_vides(carte)
    if not libres:
        return None
    x, y = random.choice(libres)
    carte[x][y] = ROCHER
    return (x, y)

def placer_rochers_aleatoire(carte, quantite): # Place un certain nombre de rochers aléatoirement sur la carte à des endroits vides
    for _ in range(quantite):
        if placer_rocher_aleatoire(carte) is None:
            break

def voisins(carte, x, y): # Détermine les cases voisines de la case de coordonnées x, y en croix
    cases_voisines = [(x-1, y), (x+1, y), (x, y-1), (x, y+1)]
    return cases_voisines

def afficher_carte(carte): # Affiche la carte ainsi qu'une légende
    print('   ' + ''.join(f'{c:3d}' for c in range(len(carte[0]))))
    for ligne, cases in enumerate(carte):
        texte = f'{ligne:3d}'
        for symbole in cases:
            texte += '  ' + symbole
        print(texte)
    print("Légende : . champs | # rocher | Q Quartier général | M Mine d'or")
    print("          A Atelier d'alchimie | G Maison des Gobelins | R Rempart de pierre")
