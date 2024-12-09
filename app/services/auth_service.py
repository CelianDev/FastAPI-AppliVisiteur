"""
Services d'authentification.

Ce module fournit des fonctions pour l'authentification et l'inscription des utilisateurs.
"""

from app.schemas.auth import LoginRequest, TokenResponse, RegisterRequest
from app.schemas.user import UserCreate, UserRead
from app.db.supabase import get_supabase_client
from app.core.config import settings
from app.utils.hash_password import verify_password, get_password_hash
from datetime import datetime, timedelta, timezone
from typing import Optional
from jose import JWTError, jwt
from uuid import UUID

def authenticate_user(email: str, password: str) -> Optional[UserRead]:
    """
    Authentifie un utilisateur en vérifiant son email et son mot de passe.

    Args:
        email (str): Adresse e-mail de l'utilisateur.
        password (str): Mot de passe en clair de l'utilisateur.

    Returns:
        Optional[UserRead]: Les informations de l'utilisateur si authentifié, sinon None.
    """

    # Récupérer le client Supabase
    supabase = get_supabase_client()

    # Récupérer l'utilisateur avec l'email fourni depuis la base de données Supabase
    response = supabase.table("users").select("*").eq("email", email).single().execute()

    # Récupérer les données de l'utilisateur depuis la réponse
    user = response.data

    # Vérifier si l'utilisateur existe
    if not user:
        # Retourner None si l'utilisateur n'existe pas
        return None

    # Vérifier si le mot de passe est correct
    if not verify_password(password, user["password"]):
        # Retourner None si le mot de passe est incorrect
        return None

    # Retourner les informations de l'utilisateur
    return UserRead(**user)

def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Génère un token JWT avec une date d'expiration.

    Args:
        data (dict): Données à encoder dans le token.
        expires_delta (Optional[timedelta]): Durée avant l'expiration du token.

    Returns:
        str: Le token JWT encodé.
    """

    # Copier les données à encoder pour éviter de les modifier
    to_encode = data.copy()

    # Calculer la date d'expiration du token
    if expires_delta:
        # Si une durée d'expiration est fournie, utiliser cette durée
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        # Sinon, utiliser la durée par défaut définie dans .env
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )

    # Ajouter l'expiration aux données à encoder
    to_encode.update({"exp": expire})

    # Encoder le token JWT
    encoded_jwt = jwt.encode(
        to_encode, settings.JWT_SECRET, algorithm=settings.ALGORITHM
    )

    # Retourner le token JWT encodé
    return encoded_jwt

def register_user(user: RegisterRequest) -> UserRead:
    """
    Inscrit un nouvel utilisateur en hachant son mot de passe et en l'enregistrant.

    Args:
        user (RegisterRequest): Données de l'utilisateur à inscrire.

    Returns:
        UserRead: Les informations de l'utilisateur créé.
    """

    # Récupérer le client Supabase
    supabase = get_supabase_client()

    # Hacher le mot de passe de l'utilisateur
    hashed_password = get_password_hash(user.password)

    # Créer un dictionnaire avec les données de l'utilisateur pour l'insertion dans la base de données
    data = {
        "username": user.username,
        "email": user.email,
        "password": hashed_password,
        "nom": user.nom,
        "prenom": user.prenom,
        "rue": user.rue,
        "ville": user.ville,
        "code_postal": user.code_postal,
        "region": user.region,
        "role": user.role,
        "date_creation": datetime.now(timezone.utc).isoformat(),
    }

    # Insérer l'utilisateur dans la base de données
    response = supabase.table("users").insert(data).execute()

    # Vérifier si l'insertion a réussi
    if not response.data:
        # Lever une exception en cas d'erreur lors de l'insertion
        raise Exception(response.error.message)

    # Récupérer les données de l'utilisateur créé
    user_data = response.data[0]

    # Retourner les informations de l'utilisateur créé
    return UserRead(**user_data)
