"""
Routeur pour les opérations d'authentification.

Ce module gère les endpoints pour la connexion et l'inscription des utilisateurs.
"""

from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.auth import LoginRequest, TokenResponse, RegisterRequest
from app.services.auth_service import (
    authenticate_user,
    create_access_token,
    register_user,
)
from app.core.config import settings
from datetime import timedelta

# Créer un routeur pour les endpoints d'authentification
router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/login", response_model=TokenResponse)
def login(form_data: LoginRequest):
    """
    Endpoint pour la connexion d'un utilisateur.

    Valide les informations d'identification et retourne un token JWT.

    Args:
        form_data (LoginRequest): Données de connexion de l'utilisateur.

    Returns:
        TokenResponse: Réponse contenant le token JWT.
    """

    # Authentifier l'utilisateur avec l'email et le mot de passe fournis
    user = authenticate_user(form_data.email, form_data.password)

    # Vérifier si l'utilisateur est authentifié
    if not user:
        # Lever une exception si l'authentification échoue
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Email ou mot de passe incorrect",
        )

    # Définir la durée de validité du token JWT
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    # Créer le token JWT
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )

    # Retourner le token dans la réponse
    return TokenResponse(access_token=access_token)

@router.post("/register", response_model=TokenResponse)
def register(form_data: RegisterRequest):
    """
    Endpoint pour l'inscription d'un nouvel utilisateur.

    Crée l'utilisateur et retourne un token JWT.

    Args:
        form_data (RegisterRequest): Données d'inscription de l'utilisateur.

    Returns:
        TokenResponse: Réponse contenant le token JWT.
    """

    # Tenter d'enregistrer le nouvel utilisateur
    try:
        # Enregistrer le nouvel utilisateur
        user = register_user(form_data)
    except Exception as e:
        # Lever une exception en cas d'erreur lors de l'inscription
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))

    # Définir la durée de validité du token JWT
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)

    # Créer le token JWT
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )

    # Retourner le token dans la réponse
    return TokenResponse(access_token=access_token)
