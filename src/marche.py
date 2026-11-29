import ressources

def prix_marche(village, config):
    variation = (village['tour'] - 1) % 4
    achat = config['prix_achat_lot'] + 2 * variation
    vente = config['prix_vente_lot'] * variation
    return achat, vente

def acheter_lueur(village, lot, config):
    if lot < 1:
        return False, "Choisis au moins un lot."
    achat, _ = prix_marche(village, config)
    prix = lot * achat
    if not ressources.payer_village(village, {'or': prix}):
        return False, f"Il faut {prix} or pour effectuer cet achat."
    ressources.modifier_ressources(village, {'lueur': lot * 10})
    return True, f"Achat : {lot * 10} lueurs pour {prix} or."

def vendre_lueur(village, lot, config):
    if lot < 1:
        return False, "Choisis au moins un lot."
    quantite = lot * 10
    if not ressources.payer_village(village, {'lueur': quantite}):
        return False, f"Il faut {quantite} lueurs pour effectuer cet vente."
    _, vente = prix_marche(village, config)
    gain = lot * vente
    ressources.modifier_ressources(village, {'or': gain})
    return True, f"Vente : -{quantite} lueurs pour +{gain} or."
