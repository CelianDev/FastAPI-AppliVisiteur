"""
Routeur pour les endpoints des comptes-rendus.

Ce module gère les opérations CRUD sur les comptes-rendus, protégées par authentification.
"""

from fastapi import APIRouter, Depends, HTTPException
from uuid import UUID
from app.dependencies import get_current_user
from app.services.rapport_service import create_rapport, get_rapport_by_id, fetch_rapport_by_visiteur_uuid
from app.schemas.rapport import RapportCreate, RapportRead
from app.schemas.user import UserRead
from typing import List

# Créer un routeur pour les comptes-rendus
router = APIRouter(prefix="/rapports", tags=["rapports"])

@router.post("/", response_model=RapportRead)
def create_new_rapport(
    rapport: RapportCreate,
    current_user: UserRead = Depends(get_current_user)
):
    """
    Crée un nouveau compte-rendu.

    Args:
        rapport (RapportCreate): Les données du compte-rendu à créer.
        current_user (UserRead): Utilisateur authentifié.

    Returns:
        RapportRead: Le compte-rendu créé.
    """
    try:
        return create_rapport(rapport)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{rapport_id}", response_model=RapportRead)
def get_rapport(rapport_id: int, current_user: UserRead = Depends(get_current_user)):
    """
    Récupère un compte-rendu par son ID.

    Args:
        rapport_id (int): Identifiant du compte-rendu.
        current_user (UserRead): Utilisateur authentifié.

    Returns:
        RapportRead: Le compte-rendu demandé.
    """
    try:
        return get_rapport_by_id(rapport_id)
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@router.get("/visiteur/{visiteur_uuid}", response_model=List[RapportRead])
def get_rapport_by_visiteur_uuid(visiteur_uuid: UUID, current_user: UserRead = Depends(get_current_user)):
    """
    Récupère les comptes-rendus d'un visiteur par son UUID.

    Args:
        visiteur_uuid (uuid): UUID du visiteur.
        current_user (UserRead): Utilisateur authentifié.

    Returns:
        List[RapportRead]: Liste des comptes-rendus du visiteur.
    """
    try:
        return fetch_rapport_by_visiteur_uuid(visiteur_uuid)
    except HTTPException as e:
        raise e
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    

# @router.delete("/{rapport_id}")
# def delete_existing_rapport(rapport_id: int, current_user: UserRead = Depends(get_current_user)):
#     """
#     Supprime un compte-rendu par son ID.

#     Args:
#         rapport_id (int): Identifiant du compte-rendu.
#         current_user (UserRead): Utilisateur authentifié.

#     Returns:
#         dict: Message de confirmation de suppression.
#     """
#     try:
#         delete_rapport(rapport_id)
#         return {"message": f"Compte-rendu {rapport_id} supprimé avec succès."}
#     except HTTPException as e:
#         raise e
#     except Exception as e:
#         raise HTTPException(status_code=500, detail=str(e))
