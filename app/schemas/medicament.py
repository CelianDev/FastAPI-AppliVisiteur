"""
Schémas Pydantic pour les données des médicaments.

Ce module définit les modèles pour les opérations CRUD sur les médicaments.
"""

from pydantic import BaseModel
from typing import Optional


# Modèle de base pour un médicament
class MedicamentBase(BaseModel):
    """
    Modèle de base pour un médicament.

    Attributes:
        depot_legal (str): Numéro de dépôt légal du médicament.
        nom_commercial (str): Nom commercial du médicament.
        composition (str): Composition du médicament.
        effets (str): Effets du médicament.
        contre_indic (str): Contre-indications du médicament.
        prix_echantillon (int): Prix de l'échantillon du médicament.
    """

    depot_legal: str
    nom_commercial: str
    composition: str
    effets: str
    contre_indic: str
    prix_echantillon: int


# Modèle pour la création d'un médicament
class MedicamentCreate(MedicamentBase):
    """
    Modèle pour la création d'un médicament.
    """

    pass  # Aucun champ supplémentaire requis pour la création


# Modèle pour la lecture d'un médicament
class MedicamentRead(MedicamentBase):
    """
    Modèle pour la lecture des informations d'un médicament.

    Attributes:
        id (int): Identifiant unique du médicament.
    """

    id: int

    class Config:
        from_attributes = True


# Modèle pour la mise à jour d'un médicament
class MedicamentUpdate(BaseModel):
    """
    Modèle pour la mise à jour des informations d'un médicament.

    Attributes:
        depot_legal (Optional[str]): Nouveau numéro de dépôt légal.
        nom_commercial (Optional[str]): Nouveau nom commercial.
        composition (Optional[str]): Nouvelle composition.
        effets (Optional[str]): Nouveaux effets.
        contre_indic (Optional[str]): Nouvelles contre-indications.
        prix_echantillon (Optional[int]): Nouveau prix de l'échantillon.
    """

    depot_legal: Optional[str] = None
    nom_commercial: Optional[str] = None
    composition: Optional[str] = None
    effets: Optional[str] = None
    contre_indic: Optional[str] = None
    prix_echantillon: Optional[int] = None
