#Tirage d'événements positifs/négatifs à chaque fin de tour.
import random
import batiments
import carte
import ressources


def probabilite_negative(tour):
    #Rend les événements négatifs plus probables avec le temps.
    return min(0.75, 0.30 + 0.01 * (tour - 1))


def gravite(tour):
    #Multiplie les effets négatifs de 5 % par tour supplémentaire.
    return 1 + 0.05 * (tour - 1)


def tirer_evenement(evenements, tour, probabilite):
    #Tire un événement autorisé selon son type, tour minimal et poids.
    if random.random() >= probabilite:
        return None
    if random.random() < probabilite_negative(tour):
        genre= "negatif"
    else:
        genre= "positif"
    event_possible = []
    for evenement in evenements:
        if evenement["type"] == genre and evenement["tour_min"] <= tour:
            event_possible.extend([evenement] * evenement["poids"])
    if len(event_possible)> 0:
        return random.choice(event_possible)
    else:
        return None


def raid_ombre(village, definitions):
    #Endommage la Quartier général, en déduisant la défense des remparts.
    bruts = int(random.randint(15, 28) * gravite(village["tour"]))
    protection = batiments.defense_totale(village, definitions)
    degats = max(0, bruts - protection)
    village["pv"] = max(0, village["pv"] - degats)
    return "Raid ennemi : perte de " + str(degats) + " PV."


def appliquer_evenement(village, evenement, definitions):
    #Applique un effet spécial puis une liste de variations de stocks.

    messages = ["ÉVÉNEMENT : " + evenement["nom"] + " - " + evenement["description"]]
    special = evenement.get("special", "")

    if special == "raid":
        messages.append(raid_ombre(village, definitions))
    elif special == "rocher":
        position = carte.placer_rocher_aleatoire(village["carte"])
        if position is None:
            messages.append("La carte est pleine : aucun rocher ajouté.")
        else:
            messages.append("Un rocher est apparu en " + str(position))
    changements = {}
    for nom, quantite in evenement["effets"].items():
        if quantite < 0:
            quantite = int(quantite * gravite(village["tour"]))
        changements[nom] = quantite



    if changements.get('soldats', 0) > 0:
        niveau = batiments.niveau_batiment(village, 'caserne')

        places = (niveau * village['soldats_par_niveau_caserne']
                  -village['ressources']['soldats'])

        changements['soldats'] = min(changements['soldats'], max(0, places))
    if changements: #si le dictionnaire changements est non vide
        ressources.modifier_ressources(village, changements)
        messages.append('Effets : ' + ressources.texte_quantites(changements))
    return messages
