#victoire,défaites , score final et bonus classement des meilleurs scores
import json
import os

def verifier_fin(village,camps):
    #renvoie victoire, défaite ou None selon l'état du monde
    for camp in camps:
        if camps["victoire"] and camp["id"] in village["camps_vaincus"]:
            return "Victoire"
        if village["pv"] <= 0 or village["tour"]> village["tour_max"]
            return " defaite"
        return None

def calculer_score(village, resultat):
    #récompense , économies , conquêtes et victoires
    total = 0
    for batiment in village["batiments"]:
        total += 10* batiment["niveau"]
    total += village["ressources"]["or"] + village["ressources"]["lueur"]//10
    total += 50 * len(village["camps_vaincus"])
    if resultat == "Victoire":
        total += 500
    return total
def afficher_fin(village,resultat):
    #affiche le résultat, le tour , la seed et le score final
    if resultat == "Victoire":
        message = "VICTOIRE ! Le village est sauvée "
    elif resultat == "abandon":
        message = "Vous avez choisi d'abandonner "
    else:
        message = "Défaite: village detruit ou limite de tours dépassée "
    score= calculer_score(village,resultat)
    print(message)
    print("Tour:", village["tour"])
    print("seed:", village["seed"])
    print("Score final:", score)

def enregistrer_score(chemin,village,resultat):
    #Ajoute un score Json , classé ensuite par points décroissants
    scores=[]
    if os.path.exist(chemin):
        with open(chemin , "r", encoding="utf-8") as fichier:
            score=json.load(fichier)
        scores.append({"score":calculer_score(village,resultat),
                       "resultat":resultat,
                       "seed":village["seed"],
                       "tour":village["tour"],})
        with open(chemin, "w", encoding="utf-8") as fichier:
            json.dump(scores, fichier, ensure_ascii=False, indent=2)

def meilleurs_scores(chemin,limite=5):
    # Renvoie le meilleur résultat :liste vide si aucun score enregistré
    if not os.path.exist(chemin):
        return[]
    with open(chemin, "r", encoding="utf-8") as fichier:
        scores=json.load(fichier)
    return sorted(scores, key=lambda x: x["score"], reverse=True)[:limite]

def afficher_scores(chemin):
    #Affiche un top 5 des précédentes parties
    classement = meilleurs_scores(chemin)
    if not classement:
        print("Aucun score enregistré pour le moment.")
        return #stop la fonction
    print("--- TOP 5 ---")
    for rang, resultat in enumerate(classement, 1):
        print("Place", rang, "|", resultat["score"], "pts |", resultat["resultat"],
              "| Tour", resultat["tour"], "| Seed", resultat["seed"])