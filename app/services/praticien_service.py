"""
Service pour la gestion des praticiens.

Ce module fournit des fonctions pour créer, récupérer et lister les praticiens.
"""

from app.schemas.praticien import PraticienCreate, PraticienRead
from app.schemas.adresse import AdresseCreate, AdresseRead
from app.db.supabase import get_supabase_client
from fastapi import HTTPException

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
    adresse_data = praticien.adresse.dict()
    adresse_response = supabase.table("Adresse").insert(adresse_data).execute()

    if not adresse_response.data:
        raise HTTPException(status_code=500, detail="Erreur lors de la création de l'adresse")

    adresse_id = adresse_response.data[0]["id"]

    # 2. Créer le praticien dans la table Praticien
    praticien_data = {
        "nom": praticien.nom,
        "prenom": praticien.prenom,
        "adresse": adresse_id,  # Associe l'adresse créée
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

    # Récupérer les données du praticien
    praticien_response = supabase.table("Praticien").select("*").eq("id", praticien_id).single().execute()
    if not praticien_response.data:
        raise HTTPException(status_code=404, detail="Praticien non trouvé")

    praticien_data = praticien_response.data

    # Récupérer les détails de l'adresse
    adresse_response = supabase.table("Adresse").select("*").eq("id", praticien_data["adresse"]).single().execute()
    if not adresse_response.data:
        raise HTTPException(status_code=404, detail="Adresse associée non trouvée")

    # Convertir les données de l'adresse en objet AdresseRead
    adresse_details = AdresseRead(**adresse_response.data)

    # Ajouter l'adresse complète dans les données du praticien
    praticien_data["adresse"] = adresse_details

    # Retourner les données du praticien avec l'adresse complète
    return PraticienRead(**praticien_data)


