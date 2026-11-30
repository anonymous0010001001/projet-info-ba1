import ressources

def prix_marche(village, config):
    variation = (village['tour'] - 1) % 4
    achat = config['prix_achat_lot'] + 2 * variation
    vente = config['prix_vente_lot'] * variation
    return achat, vente

def acheter_slime(village, lot, config):
    if lot < 1:
        return False, "Choisis au moins un lot."
    achat, _ = prix_marche(village, config)
    prix = lot * achat
    if not ressources.payer_village(village, {'or': prix}):
        return False, f"Il faut {prix} or pour effectuer cet achat."
    ressources.modifier_ressources(village, {'slime': lot * 10})
    return True, f"Achat : {lot * 10} slimes pour {prix} or."

def vendre_slime(village, lot, config):
    if lot < 1:
        return False, "Choisis au moins un lot."
    quantite = lot * 10
    if not ressources.payer_village(village, {'slime': quantite}):
        return False, f"Il faut {quantite} slimes pour effectuer cette vente."
    _, vente = prix_marche(village, config)
    gain = lot * vente
    ressources.modifier_ressources(village, {'or': gain})
    return True, f"Vente : -{quantite} slimes pour +{gain} or."
