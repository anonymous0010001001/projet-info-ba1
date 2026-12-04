#Camps, entretien et attaques contre les camps ennemis.
import random
import batiments
import ressources


def capacite(village, config): # Calcule la limite de soldats selon le niveau de la caserne.
    return (batiments.niveau_batiment(village, "caserne") * config["soldats_par_niveau_caserne"])

def former(village, config, nombre_soldat_former): # Achète des soldats sans dépasser le slime ni la capacité.
    if nombre_soldat_former == 0:
        return False, "Il faut demander au moins un gobelin."
    elif capacite(village, config) == 0:
        return False, "Construisez d’abord la Maison des Gobelins."
    elif village["ressources"]["soldats"] + nombre_soldat_former > capacite(village, config):
        return False, "La Maison des Gobelins n’a pas assez de places."

    prix = {"slime": nombre_soldat_former * config["cout_par_soldat"]}
    if not ressources.payer_village(village, prix):
        return False, "Il manque du slime : " + ressources.texte_couts(prix)
    ressources.modifier_ressources(village, {"soldats": nombre_soldat_former})
    return True, str(nombre_soldat_former) + " gobelin(s) entraîné(s)."


def entretien(village): # Retire 1 slime par gobelin ; pénurie = départ des gobelins privés de slime.
    soldats = village["ressources"]["soldats"]
    slimes = village["ressources"]["slime"]
    if soldats == 0:
        return "Aucun gobelin à entretenir."
    entretenus = min(soldats, slimes)
    village["ressources"]["slime"] -= entretenus
    village["ressources"]["soldats"] = entretenus
    if entretenus < soldats:
        return "Pénurie : "+str(soldats - entretenus) + " gobelin(s) déserte(s)."
    return "Coût : -" + str(soldats) + " slime."


def force(village): # Force d'un soldat = nombre de soldats × 10 × niveau de la caserne.
    niveau_caserne = batiments.niveau_batiment(village, 'caserne')
    return village["ressources"]["soldats"] * 10 * niveau_caserne


def camps_disponibles(village, camps): # Évite de proposer une attaque contre un camp déjà détruit.
    disponibles = []
    for camp in camps:
        if camp["id"] not in village["camps_vaincus"]:
            disponibles.append(camp)
    return disponibles


def attaquer(village, camp): # Tire le facteur combat, compare et applique pertes + éventuel butin.
    if camp['id'] in village['camps_vaincus']:
        return False, 'Ce camp a déjà été vaincu.'
    soldats = village['ressources']['soldats']
    if soldats == 0:
        return False, 'Vous ne possédez aucun gobelin.'
    force_soldat = force(village) * random.randint(80, 120) // 100
    if force_soldat >= camp['defense']:
        perte = soldats * 30 // 100
        village['ressources']['soldats'] -= perte
        ressources.modifier_ressources(village, camp['butin'])
        village['camps_vaincus'].append(camp['id'])
        return (True, "Victoire contre " + camp['nom']
                + ". Force : " + str(force_soldat) + " / " + str(camp['defense']) + ". Perte(s) : -" + str(perte)
                + ". Butin : " + ressources.texte_quantites(camp['butin']))
    perte = max(1, (soldats * 70) // 100)
    village['ressources']['soldats'] = max(0, soldats - perte)
    return (False, "Défaite contre " + camp['nom']
            + ". Force : " + str(force_soldat) + " / " + str(camp['defense']) + ". Perte(s) : -" + str(perte))
