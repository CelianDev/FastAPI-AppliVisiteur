# app/services/auth_service.py

from app.schemas.auth import LoginRequest, TokenResponse, RegisterRequest
from app.models.user import UserCreate, UserRead
from app.db.supabase import get_supabase_client
from app.core.config import settings
from datetime import datetime, timedelta, timezone
from typing import Optional
from jose import JWTError, jwt
from passlib.context import CryptContext
from uuid import UUID

# Configuration pour le hachage des mots de passe
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Vérifie si le mot de passe en clair correspond au mot de passe haché.
    """
    return pwd_context.verify(plain_password, hashed_password)


def get_password_hash(password: str) -> str:
    """
    Retourne le hachage du mot de passe en utilisant bcrypt.
    """
    return pwd_context.hash(password)


def authenticate_user(email: str, password: str) -> Optional[UserRead]:
    """
    Authentifie un utilisateur en vérifiant son email et son mot de passe.
    Retourne les informations utilisateur si authentifié, sinon None.
    """
    supabase = get_supabase_client()
    response = supabase.table("users").select("*").eq("email", email).single().execute()
    user = response.data
    if not user:
        return None
    if not verify_password(password, user["password"]):
        return None
    return UserRead(**user)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Génère un token JWT avec une date d'expiration.
    """
    to_encode = data.copy()
    if expires_delta:
        expire = datetime.now(timezone.utc) + expires_delta
    else:
        expire = datetime.now(timezone.utc) + timedelta(
            minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES
        )
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(
        to_encode, settings.JWT_SECRET, algorithm=settings.ALGORITHM
    )
    return encoded_jwt


# def register_user(user: RegisterRequest) -> UserRead:
#     """
#     Inscrit un nouvel utilisateur en hachant son mot de passe et en l'enregistrant dans Supabase.
#     Retourne les informations de l'utilisateur créé.
#     """
#     supabase = get_supabase_client()
#     hashed_password = get_password_hash(user.password)
#     data = {
#         "email": user.email,
#         "password": hashed_password,
#         "access_role": user.access_role,
#         "full_name": user.full_name,
#         "created_at": datetime.now(timezone.utc),
#     }
#     response = supabase.table("users").insert(data).execute()
#     if response.error:
#         raise Exception(response.error.message)
#     user_data = response.data[0]
#     return UserRead(**user_data)
