"""
Schémas Pydantic pour les données des utilisateurs.

Ce module définit les modèles pour les opérations CRUD sur les utilisateurs.
"""

from pydantic import BaseModel, EmailStr
from typing import Optional
from uuid import UUID
from datetime import datetime

class UserBase(BaseModel):
    """
    Modèle de base pour un utilisateur.

    Attributes:
        email (EmailStr): Adresse e-mail de l'utilisateur.
        role (int): Rôle d'accès de l'utilisateur.
    """

    # Définir les attributs de l'utilisateur
    email: EmailStr
    role: int

class UserCreate(UserBase):
    """
    Modèle pour la création d'un utilisateur.

    Attributes:
        password (str): Mot de passe de l'utilisateur.
    """

    # Définir les attributs de création de l'utilisateur
    password: str  # Le mot de passe sera haché avant d'être stocké

class UserRead(UserBase):
    """
    Modèle pour la lecture des informations d'un utilisateur.

    Attributes:
        id (UUID): Identifiant unique de l'utilisateur.
        username (str): Nom d'utilisateur de l'utilisateur.
        nom (str): Nom de famille de l'utilisateur.
        prenom (str): Prénom de l'utilisateur.
        rue (str): Rue de l'utilisateur.
        ville (str): Ville de l'utilisateur.
        code_postal (int): Code postal de l'utilisateur.
        region (int): Région de l'utilisateur.
        date_creation (datetime): Date de création de l'utilisateur.
    """

    # Définir les attributs de lecture de l'utilisateur
    id: UUID
    username: str
    nom: str
    prenom: str
    rue: str
    ville: str
    code_postal: int
    region: int
    date_creation: datetime

    # Configurer le modèle
    class Config:
        """
        Configuration du modèle.
        """
        from_attributes = True  # Permet de créer le modèle à partir d'attributs

# Ajouter une classe UserUpdate pour permettre la mise à jour des utilisateurs
class UserUpdate(BaseModel):
    """
    Modèle pour la mise à jour d'un utilisateur.

    Attributes:
        email (Optional[EmailStr]): Nouvelle adresse e-mail de l'utilisateur.
        password (Optional[str]): Nouveau mot de passe de l'utilisateur.
        role (Optional[int]): Nouveau rôle d'accès de l'utilisateur.
    """

    # Définir les attributs de mise à jour de l'utilisateur
    email: Optional[EmailStr] = None
    password: Optional[str] = None  # Si vous permettez la mise à jour du mot de passe
    role: Optional[int] = None
