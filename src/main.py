import ressources
import random
import carte
import batiments
import terrain
import marche
import donnees
import combat
import evenements
import sauvegarde

def nouveau_village(config, catalogue, seed=None):
    if seed is not None:
        random.seed(seed)
    map = carte.creer_carte(config.get('lignes', 8), config.get('colonnes', 10))
    hdv = batiments.trouver_batiment(catalogue, batiments.ID_HDV)
    map[config['hdv_ligne']][config['hdv_colonne']] = hdv['symbole']
    carte.placer_rochers_aleatoire(map, config.get('rochers_initiaux', 8))
    return {
        'nom' : 'La Vigie de Valbrume',
        'tour' : 1,
        'tour_max' : config.get('tour_max', 30),
        'seed' : seed,
        'ressources' : dict(config.get('ressources_depart', {'or': 260, 'lueur': 180, 'soldats': 0})).copy,
        'pv' : config.get('pv_depart', 130),
        'pv_max' : config.get('pv_depart', 130),
        'carte' : map,
        'batiments' : [{'id': batiments.ID_HDV, 'ligne': ligne, 'colonne': colonne, 'niveau': 1}],
        'camps_vaincus' : []
    }

def menu_construction(village, catalogue):
    for batiment in catalogue:
        if batiment.get('constructible', True):
            print(batiment['id'], batiment['nom'], ressources.texte_couts(batiment['cout']))
    bid = input("ID du bâtiment à construire :")
    x = int(input("Ligne :"))
    y = int(input("Colonne :"))
    ok, message = batiments.construction(village, catalogue, bid, x, y)
    print(message)

def menu_marche(village, config):
    achat, vente = marche.prix_marche(village, config)
    print(achat, vente)
    choix = int(input("1. Acheter \n 2. Vendre"))
    lot = int(input("Nombre de lot(s) ?"))
    if choix == 1:
        ok, message = marche.acheter_lueur(village, lot, config)
        print(message)
    elif choix == 2:
        ok, message = marche.vendre_lueur(village, lot, config)
        print(message)