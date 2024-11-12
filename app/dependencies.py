"""
Dépendances pour l'authentification.

Ce module définit les fonctions de dépendance pour l'injection des utilisateurs authentifiés.
"""

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer
from jose import JWTError, jwt
from app.core.config import settings
from app.schemas.user import UserRead
from app.services.user_service import get_user_by_id

oauth2_scheme = HTTPBearer()  # Schéma de sécurité pour extraire le token JWT


def get_current_user(token: HTTPBearer = Depends(oauth2_scheme)) -> UserRead:
    """
    Récupère l'utilisateur actuel à partir du token JWT.

    Args:
        token (HTTPBearer): Token JWT extrait de la requête.

    Returns:
        UserRead: Informations de l'utilisateur authentifié.

    Raises:
        HTTPException: Si le token est invalide ou expiré.
    """

    # Définir une exception pour les informations d'identification invalides
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Impossible de valider les informations d'identification",
    )

    # Essayer de décoder le token JWT
    try:
        # Décoder le token JWT pour obtenir le payload
        payload = jwt.decode(
            token.credentials, settings.JWT_SECRET, algorithms=[settings.ALGORITHM]
        )

        # Récupérer l'ID de l'utilisateur
        user_id: str = payload.get("sub")

        # Lever une exception si l'ID n'est pas présent
        if user_id is None:
            # Lever une exception si l'ID n'est pas présent
            raise credentials_exception

    # Lever une exception si le token est invalide
    except JWTError:
        raise credentials_exception

    # Récupérer l'utilisateur à partir de l'ID
    user = get_user_by_id(user_id)

    # Lever une exception si l'utilisateur n'est pas trouvé
    if user is None:
        raise credentials_exception

    # Retourner l'utilisateur authentifié
    return user
