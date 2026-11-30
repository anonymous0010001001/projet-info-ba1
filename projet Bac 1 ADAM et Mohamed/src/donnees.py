import json
import os

DOSSIER_PROJET = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def chemin_data(nom): # Donne l'adresse d'un fichier .json rangé dans le sous-dossier /data du projet
    return os.path.join(DOSSIER_PROJET, 'data', nom)

def chemin_src(nom): # Donne l'adresse d'un fichier .py rangé dans le sous-dossier /src du projet
    return os.path.join(DOSSIER_PROJET, 'src', nom)

def ouvrir_json(chemin): # Ouvre un fichier .json en mode lecture et le transforme en dictionnaire manipulable par Python
    with open(chemin, 'r', encoding='utf-8') as json_f:
        return json.load(json_f)

