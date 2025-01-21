"""
Schema Pydantic pour la gestion des adresses.

Ce module définit les modèles pour les opérations CRUD sur les adresses.
"""

from pydantic import BaseModel
from typing import Optional
from datetime import datetime

class AdresseBase(BaseModel):
    """
    Modèle de base pour une adresse.

    Attributes:
        rue (Optional[str]): Nom de la rue de l'adresse (facultatif).
        code_postal (str): Code postal de l'adresse.
        complement_adresse (Optional[str]): Complément d'adresse (facultatif).
    """
    rue: Optional[str] = None
    code_postal: str
    complement_adresse: Optional[str] = None

class AdresseCreate(AdresseBase):
    """
    Modèle pour créer une adresse.
    """
    pass

class AdresseRead(AdresseBase):
    """
    Modèle pour lire une adresse.

    Attributes:
        id (int): Identifiant unique de l'adresse.
    """
    id: int

    class Config:
        from_attributes = True
