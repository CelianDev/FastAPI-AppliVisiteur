from fastapi import APIRouter, Depends, HTTPException, status
from app.schemas.auth import LoginRequest, TokenResponse, RegisterRequest
from app.services.auth_service import (
    authenticate_user,
    create_access_token,
)
from app.core.config import settings
from datetime import timedelta

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenResponse)
def login(form_data: LoginRequest):
    """
    Endpoint pour la connexion d'un utilisateur.
    Valide les informations d'identification et retourne un token JWT.
    """
    user = authenticate_user(form_data.email, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
        )
    access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": str(user.id)}, expires_delta=access_token_expires
    )
    return TokenResponse(access_token=access_token)


# @router.post("/register", response_model=TokenResponse)
# def register(form_data: RegisterRequest):
#     """
#     Endpoint pour l'inscription d'un nouvel utilisateur.
#     Crée l'utilisateur et retourne un token JWT.
#     """
#     try:
#         user = register_user(form_data)
#     except Exception as e:
#         raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
#     access_token_expires = timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
#     access_token = create_access_token(
#         data={"sub": str(user.id)}, expires_delta=access_token_expires
#     )
#     return TokenResponse(access_token=access_token)
