"""
Schémas Pydantic pour les opérations d'authentification.

Ce module définit les modèles pour les requêtes et réponses liées à l'authentification.
"""

from pydantic import BaseModel, EmailStr

class LoginRequest(BaseModel):
    """
    Modèle pour la requête de connexion.

    Attributes:
        email (EmailStr): Adresse e-mail de l'utilisateur.
        password (str): Mot de passe de l'utilisateur.
    """

    # Définir les attributs de la requête de connexion
    email: EmailStr
    password: str

class TokenResponse(BaseModel):
    """
    Modèle pour la réponse contenant le token JWT.

    Attributes:
        access_token (str): Le token JWT.
        token_type (str): Le type de token (par défaut "bearer").
    """

    # Définir les attributs de la réponse contenant le token JWT
    access_token: str
    token_type: str = "bearer"

class RegisterRequest(BaseModel):
    """
    Modèle pour la requête d'inscription.

    Attributes:
        email (EmailStr): Adresse e-mail de l'utilisateur.
        password (str): Mot de passe de l'utilisateur.
        access_role (int): Rôle d'accès de l'utilisateur.
    """

    # Définir les attributs de la requête d'inscription
    email: EmailStr
    password: str
    access_role: int
