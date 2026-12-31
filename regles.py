import hashlib
from decimal import Decimal, InvalidOperation

TOLERANCE = Decimal("0.01")


def en_decimal(valeur):
    if valeur is None:
        return None
    try:
        return Decimal(valeur)
    except InvalidOperation:
        return None

def totaux_coherents(sous_total, taxes, total) -> bool:
    if sous_total is None or taxes is None or total is None:
        return False
    return abs(sous_total + taxes - total) <=TOLERANCE


def construire_piece(donnees: dict) -> dict:
    sous_total = en_decimal(donnees.get("sous_total"))
    taxes = en_decimal(donnees.get("taxes"))
    total = en_decimal(donnees.get("total"))

    champs_presents = bool(donnees.get("numero")) and bool(donnees.get("fournisseur")) and total is not None

    if champs_presents and totaux_coherents (sous_total, taxes, total):
        statut = "pending_validation"
    else:
        statut = "needs_review"

    return {
        "id": hashlib.sha256(donnees["fichier"].encode("utf-8")).hexdigest(),
        "fichier": donnees["fichier"],
        "numero": donnees.get("numero"),
        "fournisseur": donnees.get("fournisseur") or "inconnu",
        "date": donnees.get("date"),
        "sous_total": donnees.get("sous_total"),
        "taxes": donnees.get("taxes"),
        "total": donnees.get("total"),
        "statut": statut,
    }