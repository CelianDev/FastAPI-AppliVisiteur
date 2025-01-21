"""
Service pour la gestion des médicaments.

Ce module fournit des fonctions pour créer, récupérer et lister les médicaments.
"""

from app.schemas.medicament import MedicamentCreate, MedicamentRead
from app.db.supabase import get_supabase_client
from fastapi import HTTPException
from typing import List


def create_medicament(medicament: MedicamentCreate) -> MedicamentRead:
    """
    Crée un nouveau médicament dans la base de données.

    Args:
        medicament (MedicamentCreate): Les données du médicament à insérer.

    Returns:
        MedicamentRead: Le médicament créé avec son ID.
    """
    supabase = get_supabase_client()

    response = supabase.table("Medicament").insert(medicament.model_dump()).execute()

    if not response.data:
        raise HTTPException(status_code=500, detail="Erreur lors de la création du médicament")

    return MedicamentRead(**response.data[0])


def get_all_medicaments() -> List[MedicamentRead]:
    """
    Récupère tous les médicaments de la base de données.

    Returns:
        List[MedicamentRead]: Liste des médicaments existants.
    """
    supabase = get_supabase_client()

    response = supabase.table("Medicament").select("*").execute()

    if not response.data:
        return []

    return [MedicamentRead(**medicament) for medicament in response.data]


def get_medicament_by_id(medicament_id: int) -> MedicamentRead:
    """
    Récupère un médicament par son ID.

    Args:
        medicament_id (int): Identifiant unique du médicament.

    Returns:
        MedicamentRead: Les données du médicament.

    Raises:
        HTTPException: Si le médicament n'est pas trouvé.
    """
    supabase = get_supabase_client()

    response = supabase.table("Medicament").select("*").eq("id", medicament_id).single().execute()

    if not response.data:
        raise HTTPException(status_code=404, detail="Médicament non trouvé")

    return MedicamentRead(**response.data)
