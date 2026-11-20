def budget_village(village, cout): # Indique si un objet est dans le budget du village ou non
    for nom, quantite in cout.items():
        if quantite < 0 or village['ressources'].get(nom, 0) < quantite:
            return False
    return True

def payer_village(village, cout): # Paye des une liste d'objets et soustrait leur prix au budget du village
    if not budget_village(village, cout):
        return False
    for nom, quantite in cout.items():
        village['ressources'][nom] -= quantite
    return True

def modifier_ressources(village, flux): # Modifie les ressources du village à travers des flux entrants/sortants
    for nom, quantite in flux.items():
        initial = village['ressources'].get(nom, 0)
        village['ressources'][nom] = max(0, initial + quantite)


def texte_quantites(quantites): # Indique les flux de ressources
    flux = []
    if quantites == {}:
        return 'aucune ressource'
    for nom, quantite in quantites.items():
        flux.append(f"{quantite:+d} {nom}")
    texte = ", ".join(flux)
    return texte

def texte_couts(couts): # Indique les flux de couts
    flux = []
    if couts == {}:
        return 'gratuit'
    for nom, quantite in couts.items():
        flux.append(f"{quantite} {nom}")
    texte = ", ".join(flux)
    return texte

def afficher_ressources(village): # Affiche les valeurs des clés or, lueur, soldats, pv et pv_max du village
    piece = village['ressources']['or']
    lueur = village['ressources']['lueur']
    soldats = village['ressources']['soldats']
    pv, pv_max = village['pv'], village['pv_max']
    print(f'Or : {piece}, Lueur : {lueur}, Soldats : {soldats} | PV : {pv}/{pv_max}')
