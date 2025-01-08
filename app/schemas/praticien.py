"""
Schémas Pydantic pour les données des praticiens.

Ce module définit les modèles pour les opérations CRUD sur les praticiens.
"""

from pydantic import BaseModel
from app.schemas.adresse import AdresseCreate, AdresseRead
from datetime import datetime

class PraticienBase(BaseModel):
    """
    Modèle de base pour un praticien.

    Attributes:
        nom (str): Nom du praticien.
        prenom (str): Prénom du praticien.
        adresse (AdresseCreate): Adresse du praticien.
        specialite (int): Identifiant de la spécialité du praticien.
    """
    nom: str
    prenom: str
    adresse: AdresseCreate
    specialite: int

class PraticienCreate(PraticienBase):
    """
    Modèle pour créer un praticien.
    """
    pass

class PraticienRead(PraticienBase):
    """
    Modèle pour lire un praticien.

    Attributes:
        id (int): Identifiant unique du praticien.
        adresse (AdresseRead): Adresse du praticien.
    """
    id: int
    adresse: AdresseRead

    class Config:
        from_attributes = True
