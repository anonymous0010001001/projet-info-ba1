import ressources
import random
import carte
import batiments
import terrain
import marche
import donnees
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

def menu_construction(village, catalogue):
    # Présente les bâtiments et demande où construire.
    for batiment in catalogue:
        if batiment.get('constructible', True):
            print(batiment['id'], batiment['nom'], ressources.texte_couts(batiment['cout']))
    bid = input("ID du bâtiment à construire : ").strip()
    if bid:
        position = interface.demander_case(village['carte'])
        if position is not None:
            x, y = position
            ok, message = batiments.construction(village, catalogue, bid, x, y)
            interface.afficher_resultat(ok, message)


def menu_marche(village, config):
    achat, vente = marche.prix_marche(village, config)
    print("Achat :", achat, "| Vente :", vente)
    choix = interface.demander_entier("1. Acheter\n2. Vendre\nChoix : ", 1, 2)
    if choix is None:
        return
    maximum = village['ressources']['slime'] // 10
    if choix == 1:
        maximum = village['ressources']['or'] // achat
    if maximum < 1:
        interface.afficher_resultat(False, "Ressources insuffisantes.")
        return
    lot = interface.demander_entier("Nombre de lot(s) ? ", 1, maximum)
    if lot is None:
        return
    if choix == 1:
        ok, message = marche.acheter_slime(village, lot, config)
    else:
        ok, message = marche.vendre_slime(village, lot, config)
    interface.afficher_resultat(ok, message)


def main():
    # Charge les données et propose de reprendre la sauvegarde.
    config = donnees.ouvrir_json(donnees.chemin_data('config.json'))
    catalogue = donnees.ouvrir_json(donnees.chemin_data('batiments.json'))
    camps = donnees.ouvrir_json(donnees.chemin_data('camps.json'))
    liste_evenements = donnees.ouvrir_json(donnees.chemin_data('evenements.json'))
    chemin_sauvegarde = donnees.chemin_data('sauvegarde.json')
    chemin_scores = donnees.chemin_data('scores.json')

    village = sauvegarde.charger_partie(chemin_sauvegarde)
    if village is None or not interface.confirmer("Reprendre la partie ? "):
        village = nouveau_village(config, catalogue, interface.demander_seed())

    resultat = partie.verifier_fin(village, camps)
    while resultat is None:
        interface.afficher_titre(village)
        ressources.afficher_ressources(village)
        interface.afficher_menu()
        choix = interface.demander_entier("Choix (vide = abandonner) : ", 1, 12)

        if choix == 1:
            menu_construction(village, catalogue)
        elif choix == 2:
            position = interface.demander_case(village['carte'])
            if position is not None:
                x, y = position
                ok, message = batiments.ameliorer(village, catalogue, x, y)
                interface.afficher_resultat(ok, message)
        elif choix == 3:
            maximum = armee.capacite_armee(village, config) - village['ressources']['soldats']
            nombre = interface.demander_entier("Nombre de gobelins : ", 1, max(1, maximum))
            if nombre is not None:
                ok, message = armee.former_soldats(village, config, nombre)
                interface.afficher_resultat(ok, message)
        elif choix == 4:
            disponibles = armee.camps_disponibles(village, camps)
            if disponibles:
                for numero, camp in enumerate(disponibles, 1):
                    print(numero, camp['nom'], "| Défense :", camp['defense'])
                numero = interface.demander_entier("Camp : ", 1, len(disponibles))
                if numero is not None:
                    ok, message = armee.attaquer(village, disponibles[numero - 1])
                    interface.afficher_resultat(ok, message)
            else:
                print("Aucun camp disponible.")
        elif choix == 5:
            carte.afficher_carte(village['carte'])
            print("Rochers :", terrain.compter_rocher(village))
            for batiment in village['batiments']:
                definition = batiments.trouver_batiment(catalogue, batiment['id'])
                print(definition['nom'], "| Niveau", batiment['niveau'],
                      "| Case", batiment['ligne'], batiment['colonne'])
        elif choix == 6:
            gain = batiments.produire(village, catalogue)
            print("Production :", ressources.texte_quantites(gain))
            print(armee.entretien_soldats(village))
            evenement = evenements.tirer_evenement(
                liste_evenements, village['tour'], config['proba_evenement']
            )
            if evenement is not None:
                for message in evenements.appliquer_evenement(village, evenement, catalogue):
                    print(message)
            village['tour'] += 1
        elif choix == 7:
            menu_marche(village, config)
        elif choix == 8:
            position = interface.demander_case(village['carte'])
            if position is not None:
                x, y = position
                ok, message = terrain.retirer_rocher(village, x, y)
                interface.afficher_resultat(ok, message)
        elif choix == 9:
            position = interface.demander_case(village['carte'])
            if position is not None:
                x, y = position
                ok, message = batiments.demolir(village, catalogue, config, x, y)
                interface.afficher_resultat(ok, message)
        elif choix == 10:
            partie.afficher_scores(chemin_scores)
        elif choix == 11:
            sauvegarde.sauvegarder(village, chemin_sauvegarde)
            print("Partie sauvegardée.")
            return
        elif (choix == 12 or choix is None) and interface.confirmer("Abandonner la partie ? "):
            resultat = 'abandon'

        if resultat is None:
            resultat = partie.verifier_fin(village, camps)

    partie.afficher_fin(village, resultat)
    partie.enregistrer_score(chemin_scores, village, resultat)
    sauvegarde.supprimer_sauvegarde(chemin_sauvegarde)


if __name__ == '__main__':
    main()