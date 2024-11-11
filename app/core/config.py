"""
Module de configuration de l'application.

Ce module charge les variables d'environnement à partir du fichier `.env` et définit
les paramètres globaux de l'application en utilisant `BaseSettings` de Pydantic.
"""

from pydantic_settings import BaseSettings
from dotenv import load_dotenv
import os

# Charger les variables d'environnement depuis le fichier .env
load_dotenv()

class Settings(BaseSettings):
    """
    Classe de configuration pour gérer les variables d'environnement de l'application.
    """

    # Déclaration des variables d'environnement
    # Supabase
    SUPABASE_URL: str  # URL de l'instance Supabase
    SUPABASE_PUBLIC_KEY: str  # Clé publique pour Supabase
    SUPABASE_SECRET_KEY: str  # Clé secrète pour Supabase
    JWT_SECRET: str  # Clé secrète pour signer les tokens JWT

    # Algorithme de chiffrement pour le JWT
    ALGORITHM: str = "HS256"  # Algorithme utilisé pour le JWT
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30  # Durée de validité du token JWT en minutes

    class Config:
        """
        Configuration supplémentaire pour la classe Settings.
        """
        env_file = ".env"  # Spécifie le fichier d'environnement à utiliser

# Créer une instance de Settings pour accéder aux variables de configuration
settings = Settings()
