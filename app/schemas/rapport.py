"""
Schémas Pydantic pour les données des comptes-rendus.

Ce module définit les modèles pour les requêtes et réponses liées aux comptes-rendus.
"""

from pydantic import BaseModel
from app.schemas.medicament import MedicamentRead  # Importer le modèle MedicamentRead
from typing import List, Optional
from uuid import UUID
from datetime import datetime


# Modèle de base pour un compte-rendu
class RapportBase(BaseModel):
    """
    Modèle de base pour un compte-rendu.

    Attributes:
        date_visite (datetime): Date de la visite.
        bilan (str): Détails du bilan de la visite.
        motif (str): Motif de la visite.
        praticien (int): Identifiant du praticien visité.
    """

    date_visite: datetime
    bilan: str
    motif: str
    praticien: int


# Modèle pour créer un compte-rendu
class RapportCreate(RapportBase):
    """
    Modèle pour la création d'un compte-rendu.

    Attributes:
        uuid_visiteur (UUID): Identifiant de l'utilisateur visiteur associé.
        medicaments (List[dict]): Liste des médicaments avec leur quantité.
    """

    uuid_visiteur: UUID  # Clé étrangère vers User
    medicaments: Optional[List[dict]] = (
        None  # Liste des médicaments (id_medicament, quantite)
    )


class RapportMedicamentRead(MedicamentRead):
    """
    Modèle pour la lecture des détails d'un médicament dans un compte-rendu.
    Hérite de MedicamentRead pour y ajouter les champs 'quantite' et 'presenter'.

    Attributes:
        quantite (int): Quantité du médicament.
        presenter (bool): Indique si le médicament a été présenté.
    """

    quantite: int
    presenter: bool


# Modèle pour la lecture d'un compte-rendu
class RapportRead(RapportBase):
    """
    Modèle pour la lecture des détails d'un compte-rendu.

    Attributes:
        id (int): Identifiant unique du compte-rendu.
        uuid_visiteur (UUID): Identifiant du visiteur associé.
        date_enregistrement (datetime): Date d'enregistrement du compte-rendu.
        praticien (int): Identifiant du praticien visité
        medicaments (List[MedicamentRead]): Liste des médicaments associés.
    """

    id: int
    uuid_visiteur: UUID
    date_enregistrement: datetime
    praticien: dict
    medicaments: List[RapportMedicamentRead] = []

    class Config:
        from_attributes = True


# Modèle pour la mise à jour d'un compte-rendu
# class RapportUpdate(BaseModel):
#     """
#     Modèle pour la mise à jour d'un compte-rendu.

#     Attributes:
#         date_visite (Optional[datetime]): Nouvelle date de la visite.
#         bilan (Optional[str]): Nouveau bilan.
#         motif (Optional[str]): Nouveau motif.
#         medicaments (Optional[List[dict]]): Liste mise à jour des médicaments.
#     """
#     date_visite: Optional[datetime] = None
#     bilan: Optional[str] = None
#     motif: Optional[str] = None
#     medicaments: Optional[List[dict]] = None
