from regles import construire_piece

FACTURE = {
    "fichier": "entrants/SIRN-4471.pdf",
    "numero": "SIRN-4471",
    "fournisseur": "Sirius Informatique",
    "date": "2026-09-18",
    "sous_total": "947.45",
    "taxes": "141.88",
    "total": "1089.33",
}


def test_facture_coherente_attend_validation():
    assert construire_piece(FACTURE)["statut"] == "pending_validation"


def test_totaux_incoherents_vont_en_revision():
    facture = {**FACTURE, "total": "1189.33"}
    assert construire_piece(facture)["statut"] == "needs_review"


def test_numero_manquant_va_en_revision():
    facture = {**FACTURE, "numero": None}
    assert construire_piece(facture)["statut"] == "needs_review"


def test_meme_fichier_meme_identifiant():
    assert construire_piece(FACTURE)["id"] == construire_piece(dict(FACTURE))["id"]

def test_fournisseur_manquant_devient_inconnu():
    facture = {**FACTURE, "fournisseur": None}

    piece = construire_piece(facture)

    assert piece["fournisseur"] == "inconnu"
    assert piece["statut"] == "needs_review"
