"""
Service pour la gestion des praticiens.

Ce module fournit des fonctions pour créer, récupérer et lister les praticiens.
"""

from app.schemas.praticien import PraticienCreate, PraticienRead
from app.schemas.adresse import AdresseCreate, AdresseRead
from app.db.supabase import get_supabase_client
from fastapi import HTTPException
from typing import List

def create_praticien(praticien: PraticienCreate) -> PraticienRead:
    """
    Crée un nouveau praticien dans la base de données avec une adresse.

    Args:
        praticien (PraticienCreate): Les données du praticien à insérer.

    Returns:
        PraticienRead: Le praticien créé avec son ID et les détails complets de l'adresse.
    """
    supabase = get_supabase_client()

    # 1. Créer l'adresse dans la table Adresse
    adresse_data = praticien.adresse.model_dump()
    adresse_response = supabase.table("Adresse").insert(adresse_data).execute()

    if not adresse_response.data:
        raise HTTPException(status_code=500, detail="Erreur lors de la création de l'adresse")

    adresse_id = adresse_response.data[0]["id"]

    # 2. Créer le praticien dans la table Praticien
    praticien_data = {
        "nom": praticien.nom,
        "prenom": praticien.prenom,
        "adresse": adresse_id,
        "specialite": praticien.specialite,
    }
    praticien_response = supabase.table("Praticien").insert(praticien_data).execute()

    if not praticien_response.data:
        raise HTTPException(status_code=500, detail="Erreur lors de la création du praticien")

    praticien_id = praticien_response.data[0]["id"]

    # 3. Récupérer les détails complets du praticien
    return get_praticien_by_id(praticien_id)

def get_praticien_by_id(praticien_id: int) -> PraticienRead:
    """
    Récupère un praticien par son ID avec les détails complets de l'adresse.

    Args:
        praticien_id (int): Identifiant du praticien.

    Returns:
        PraticienRead: Le praticien avec l'adresse complète.
    """
    supabase = get_supabase_client()

    praticien_response = supabase.table("Praticien").select("*").eq("id", praticien_id).single().execute()
    if not praticien_response.data:
        raise HTTPException(status_code=404, detail="Praticien non trouvé")

    praticien_data = praticien_response.data

    adresse_response = supabase.table("Adresse").select("*").eq("id", praticien_data["adresse"]).single().execute()
    if not adresse_response.data:
        raise HTTPException(status_code=404, detail="Adresse associée non trouvée")

    adresse_details = AdresseRead(**adresse_response.data)
    praticien_data["adresse"] = adresse_details

    return PraticienRead(**praticien_data)

def get_all_praticiens() -> List[PraticienRead]:
    """
    Récupère la liste de tous les praticiens.
    Returns:
        List[PraticienRead]: Liste des praticiens.
    """
    supabase = get_supabase_client()

    # On fait une seule requête qui récupère praticien + adresse
    response = (
        supabase
        .table("Praticien")
        .select("*, adresse:Adresse(*)")
        .execute()
    )

    if not response.data:
        raise HTTPException(status_code=404, detail="Aucun praticien trouvé")

    praticiens = []
    for praticien_data in response.data:
        # Extraire l'objet "adresse" et construire un AdresseRead
        adresse_data = praticien_data.pop("adresse", None)
        if adresse_data:
            praticien_data["adresse"] = AdresseRead(**adresse_data)
        
        # Construire le PraticienRead
        praticiens.append(PraticienRead(**praticien_data))

    return praticiens

