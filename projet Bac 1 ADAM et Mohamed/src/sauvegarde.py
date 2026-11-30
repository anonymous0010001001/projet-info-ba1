#bonus : sauvegarder la partie dans un fichier JSON et la reprendre
import json
import os
def sauvegarder (village,chemin):
    #écrit le dictionnaire village en JSON lisible

    with open(chemin,"w",encoding="utf-8") as fichier:
        json.dump(village,fichier,ensure_ascii=False,indent=2)
def charger_partie(chemin):
    # renvoie la partie enregistrée ou None si elle n'existe pas
    if not os.path.exists(chemin):
        return None
    with open(chemin,"r",encoding="utf-8") as fichier:
        return json.load(fichier)
def supprimer_sauvegarde(chemin):
    #supprime le fichier sauvegarde à la fin d'une vraie partie
    if os.path.exists(chemin):
        os.remove(chemin)
