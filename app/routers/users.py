"""
Routeur pour les endpoints protégés nécessitant une authentification.

Ce module gère les opérations sur les utilisateurs authentifiés.
"""

from fastapi import APIRouter, Depends
from app.dependencies import get_current_user
from app.schemas.user import UserRead

# Créer un routeur pour les endpoints protégés
router = APIRouter(prefix="/protected", tags=["protected"])

# Endpoint pour récupérer les informations de l'utilisateur actuel
@router.get("/me", response_model=UserRead)
def read_current_user(current_user: UserRead = Depends(get_current_user)):
    """
    Récupère les informations de l'utilisateur authentifié.

    Args:
        current_user (UserRead): Informations de l'utilisateur actuel injectées par Depends.

    Returns:
        UserRead: Données de l'utilisateur authentifié.
    """

    # Retourner les informations de l'utilisateur actuel
    return current_user
