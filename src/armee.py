#Camps, entretien et attaques contre les camps ennemis.
import random
import batiments
import ressources


def capacite_armee(village, config):
    #Calcule la limite de soldats selon le niveau de la caserne.
    return (batiments.niveau_batiment(village, "caserne")*config["soldats_par_niveau_caserne"])

def former_soldats(village, config, nombre):
    #Achète des soldats sans dépasser l'lueur ni la capacité.
    if nombre < 1:
        return False, "Il faut demander au moins un soldat."
    if capacite_armee(village, config) == 0:
        return False, "Construisez d’abord une caserne."
    if village["ressources"]["soldats"] + nombre > capacite_armee(village, config):
        return False, "La caserne n’a pas assez de places."

    prix = {"lueur": nombre * config["cout_soldat"]}
    if not ressources.payer_village(village, prix):
        return False, "Il manque de la lueur : " + ressources.texte_couts(prix)
    ressources.modifier_ressources(village, {"soldats": nombre})
    return True, str(nombre)+" Veilleurs entraînés."


def entretien_soldats(village):
    #Retire 1 lueur par Veilleur ; pénurie = départ des Veilleurs privés de lumière."""
    soldats = village["ressources"]["soldats"]
    disponibles = village["ressources"]["lueur"]
    if soldats == 0:
        return "Entretien : aucun soldat à entretenir."
    entretenus = min(soldats, disponibles)
    village['ressources']['lueur'] -= entretenus
    village['ressources']['soldats'] = entretenus
    if entretenus < soldats:
        return " Entretien : "+str(soldats - entretenus)+" Veilleur(s) désertent."
    return "Entretien : -" str(soldats) +"lueur."


def force_armee(village):
    #Force sans le facteur de hasard : soldats × 10 × niveau caserne.
    niveau = batiments.niveau_batiment(village, 'caserne')
    return village['ressources']['soldats'] * 10 * niveau


def camps_disponibles(village, camps):
    #Évite de proposer une attaque contre un camp déjà détruit.
    disponibles = []
    for camp in camps:
        if camp["id"] not in village['camps_vaincus']:
            disponibles.append(camp)
    return disponibles


def attaquer(village, camp):
    #Tire le facteur combat, compare et applique pertes + éventuel butin.
    if camp['id'] in village['camps_vaincus']:
        return False, 'Ce camp a déjà été vaincu.'
    soldats = village['ressources']['soldats']
    if soldats < 1:
        return False, 'Vous ne possédez aucun soldat.'
    force = force_armee(village) * random.randint(80, 120) // 100
    if force >= camp['defense']:
        pertes = soldats * 30 // 100
        village['ressources']['soldats'] -= pertes
        ressources.modifier_ressources(village, camp['butin'])
        village['camps_vaincus'].append(camp['id'])


        return (True, "Victoire contre " + camp['nom']
                 + ". Force : " + str(force) + " / " + str(camp['defense']) + ". Pertes : " + str(pertes)
                 + ". Butin : " + ressources.texte_quantites(camp['butin']))

    pertes = max(1, soldats * 70 // 100)
    village['ressources']['soldats'] = max(0, soldats - pertes)

    return (False, "Défaite contre " + camp['nom'] + ". Force : "
            + str(force) + " / " + str(camp['defense']) + ". Pertes : " + str(pertes))
