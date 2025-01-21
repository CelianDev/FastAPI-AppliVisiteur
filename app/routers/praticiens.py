"""
Routeur pour les endpoints des praticiens.

Ce module gère les opérations CRUD sur les praticiens, protégées par authentification.
"""

from fastapi import APIRouter, Depends, HTTPException
from app.dependencies import get_current_user
from app.services.praticien_service import create_praticien, get_praticien_by_id, get_all_praticiens
from app.schemas.praticien import PraticienCreate, PraticienRead
from app.schemas.user import UserRead
from typing import List

router = APIRouter(prefix="/praticiens", tags=["praticiens"])

@router.post("/", response_model=PraticienRead)
def create_new_praticien(
    praticien: PraticienCreate,
    current_user: UserRead = Depends(get_current_user)
):
    """
    Crée un nouveau praticien avec une adresse associée.

    Args:
        praticien (PraticienCreate): Les données du praticien à créer.
        current_user (UserRead): Utilisateur authentifié.

    Returns:
        PraticienRead: Le praticien créé.
    """
    try:
        return create_praticien(praticien)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/{praticien_id}", response_model=PraticienRead)
def get_praticien(praticien_id: int, current_user: UserRead = Depends(get_current_user)):
    """
    Récupère un praticien par son ID.

    Args:
        praticien_id (int): Identifiant du praticien.
        current_user (UserRead): Utilisateur authentifié.

    Returns:
        PraticienRead: Le praticien demandé.
    """
    try:
        return get_praticien_by_id(praticien_id)
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/", response_model=List[PraticienRead])
def list_all_praticiens(current_user: UserRead = Depends(get_current_user)):
    """
    Récupère la liste complète des praticiens.

    Args:
        current_user (UserRead): Utilisateur authentifié.

    Returns:
        List[PraticienRead]: Liste des praticiens disponibles.
    """
    try:
        return get_all_praticiens()
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
