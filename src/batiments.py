import carte
import ressources

ID_HDV = 'hdv'

def trouver_batiment(catalogue, bid): # Retourne le dictionnaire du batiment parmi le catalogue des batiments.
    for batiment in catalogue:
        if batiment.get('id') == bid:
            return batiment
    return None

def batiment_valide(village, x, y): # Verifie si un batiment est construit à des coordonées (x, y) dans le village.
    for batiment in village['batiments']:
        if batiment['ligne'] == x and batiment['colonne'] == y:
            return batiment
    return None

def niveau_max(village): # Niveau maximal auquel un batiment peut être améliorer (= niveau de l'hdv)
    for batiment in village['batiments']:
        if batiment.get('id') == ID_HDV:
            return batiment['niveau']
    return 1

def prerequis(village, batiment): # Vérifie que tous les batiments prérequis sont construits à un niveau requis
    prerequis = batiment.get('prerequis', {})
    for id_requis, niveau_requis in prerequis.items():
        res = False
        for batiment in village.get('batiments', []):
            if batiment['id'] == id_requis and batiment['niveau'] >= niveau_requis:
                res = True
        if not res:
            return False
    return True

def cout_amelioration(batiment, niveau_actuel): # Retourne le cout nécessaire à l'amélioration d'un batiment pour le faire passer  d'un niveau
    cout = {}
    for ressource, montant in batiment.get('cout', {}).items():
        cout[ressource] = montant * niveau_actuel
    return cout

def construction(village, catalogue, bid, x, y): # Vérifie si un bâtiment peut être construit ou non en testant une série de conditions auquel cas le construit.
    message = ""
    ok = False
    batiment = trouver_batiment(catalogue, bid)
    if batiment is None:
        message = "Bâtiment introuvable dans le catalogue."
    elif not batiment['constructible']:
        message = "Ce bâtiment ne peut pas être construit à cet endroit."
    elif not carte.case_vide(village['carte'], x, y):
        message = "Cette case n'est pas vide."
    elif batiment_valide(village, x, y) is not None:
        message = "Un batiment occupe déjà cette case."
    elif not prerequis(village, batiment):
        message = "Le niveau des bâtiments du village n'a pas atteint le niveau requis."
    elif not ressources.payer_village(village['ressources'], batiment['cout']):
        message = "Ressources insuffisantes."
    else:
        village['batiments'].append({
            'id': bid,
            'ligne': x,
            'colonne': y,
            'niveau': 1
        })
        ok = True
        message = f"{batiment['nom']} a été construit !"
    return ok, message

def ameliorer(village, catalogue, x, y): # Vérifie si un bâtiment peut être améliorer auquel cas l'améliore.
    ok = False
    message = ""
    case = batiment_valide(village, x, y)
    if case is None:
        message = "Aucun bâtiment sur cette case."
    else:
        batiment = trouver_batiment(catalogue, case['id'])
        if batiment is None:
            message = "Bâtiment introuvable dans le catalogue."
        elif case['niveau'] >= batiment['niveau_max']:
            message = "Ce bâtiment est déjà au niveau max."
        elif case['id'] != ID_HDV and case['niveau'] >= niveau_max(village):
            message = "Améliorez d'abord l'Hôtel des monnaies."
        else:
            cout = cout_amelioration(batiment, case['niveau'])
            if not ressources.payer_village(village, cout):
                message = "Ressources insuffisantes."
            else:
                case['niveau'] += 1
                if case['id'] == ID_HDV:
                    bonus = batiment.get('bonus_pv', 0)
                    village['pv_max'] = village.get('pv_max', 0) + bonus
                    village['pv'] = village.get('pv', 0) + bonus
                ok = True
                message = f"{batiment['nom']} a été amélioré au niveau {case['niveau']} !"
    return ok, message

def produire(village, catalogue): # Applique les gains de chaque bâtiment au village.
    gain = {}
    for b in village.get('batiments', []):
        batiment = trouver_batiment(catalogue, b['id'])
        if batiment is None:
            continue
        for ressource, montant in batiment.get('production', {}).items():
            gain[ressource] = gain.get(ressource, 0) + montant * b['niveau']
    ressources.modifier_ressources(village, gain)
    return gain






