
def demander_entier(message,mini,maxi):
    """redemande tant que l'entrée ne représente pas un entier autorisé"""
    while True:
        saisie = input(message).strip()
        if saisie=="":
            return None
        if saisie.isascii() and saisie.isdigit():
            #isascii vérifie que ce sont des caractères et isdigit que ce sont des chiffres
            #isascii() évite les erreurs avec int()
            # , car isdigit() accepte des caractères comme "²" que int() ne peut pas convertir.
            nombre=int(saisie)
            if mini<= nombre <=maxi:
                return nombre
        print("Entrée invalide : nombre entre", mini, "et", maxi, "(vide = annuler).")

def demander_case(carte):
    #Accepte deux entiers séparés par un espace mais jamais avec une virgule
    while True:
        saisie = input("case(ligne colonne,vide=annuler):").strip()
        if saisie=="":
            return None
        parties = saisie.split() #transforme en liste de 2 caractères
        if len(parties)!= 2:
            print("Écris deux nombres séparés par un espace.")
            continue #il recommence la boucle en cas de mauvais input
        if not (parties[0].isascii() and parties[0].isdigit()
            and parties[1].isascii()and parties[1].isdigit()):
            print("Veuillez entrer deux chiffres")
            continue
        ligne = int(parties[0])
        colonne = int(parties[1])
        if 0<=ligne<len(carte) and 0<=colonne<len(carte[ligne]):
            return (ligne,colonne)
        print("Position hors carte.")

def afficher_seed():
    import random
    seed= random.randint(1,9999)
    print("Seed de la partie:",seed )
    return seed
#seed associé à la  carte


def demander_seed():
    #demande un seed au joueur ,
    # s'il veut rejouer la partie sur l'ancienne carte

    saisie= input("seed(vide= partie aléatoire): " ).strip()
    return saisie or None


def confirmer(message):
    #renvoie True pour oui et False pour non, avec re-questionnement
    while True :
        reponse=input(message +"(oui/non):").strip().lower()
        if reponse== "oui":
            return True
        if reponse=="non":
            return False
        else:
            print("Veuillez indiquer oui ou non en entier")

def afficher_titre(village):
    #affiche le nom du village, le tour et la seed

    if village["seed"] is not None:
        seed = village["seed"]
    else:
        seed = "aléatoire"

    print("Village :", village["nom"])
    print("Tour :", village["tour"], "/", village["tour_max"])
    print("Seed :", seed)

def afficher_menu():
    print("=== MENU ===")
    print("1. Construire")
    print("2. Améliorer")
    print("3. Former des gobelins")
    print("4. Attaquer")
    print("5. Voir le village")
    print("6. Terminer le tour")
    print("7. Marché")
    print("8. Déblayer")
    print("9. Démolir")
    print("10. Scores")
    print("11. Sauver et quitter")
    print("12. Abandonner")

def afficher_resultat(reussi, message):
    if reussi:
        print("OK :", message)
    else:
        print("Impossible :", message)









