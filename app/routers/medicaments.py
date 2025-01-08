"""
Routeur pour les endpoints des médicaments.

Ce module permet de créer et récupérer les médicaments, avec protection par authentification.
"""

from fastapi import APIRouter, Depends
from app.schemas.medicament import MedicamentCreate, MedicamentRead
from app.services.medicament_service import create_medicament, get_all_medicaments, get_medicament_by_id
from app.schemas.user import UserRead
from app.dependencies import get_current_user
from typing import List

# Création du routeur
router = APIRouter(prefix="/medicaments", tags=["medicaments"])


@router.post("/", response_model=MedicamentRead)
def create_new_medicament(
    medicament: MedicamentCreate,
    current_user: UserRead = Depends(get_current_user)
):
    """
    Crée un nouveau médicament (protégé).

    Args:
        medicament (MedicamentCreate): Données du médicament à créer.
        current_user (UserRead): Utilisateur authentifié (injecté par FastAPI).

    Returns:
        MedicamentRead: Le médicament créé.
    """
    return create_medicament(medicament)


@router.get("/", response_model=List[MedicamentRead])
def list_all_medicaments(
    current_user: UserRead = Depends(get_current_user)
):
    """
    Liste tous les médicaments existants (protégé).

    Args:
        current_user (UserRead): Utilisateur authentifié (injecté par FastAPI).

    Returns:
        List[MedicamentRead]: Liste des médicaments.
    """
    return get_all_medicaments()


@router.get("/{medicament_id}", response_model=MedicamentRead)
def get_single_medicament(
    medicament_id: int,
    current_user: UserRead = Depends(get_current_user)
):
    """
    Récupère un médicament par son ID (protégé).

    Args:
        medicament_id (int): Identifiant unique du médicament.
        current_user (UserRead): Utilisateur authentifié (injecté par FastAPI).

    Returns:
        MedicamentRead: Le médicament correspondant.
    """
    return get_medicament_by_id(medicament_id)
