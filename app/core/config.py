# config.py
from pydantic import BaseSettings
from dotenv import load_dotenv
import os

# Charger les variables d’environnement depuis le fichier .env
load_dotenv()

class Settings(BaseSettings):

    # Déclarer les variables d’environnement
    # Supabase
    SUPABASE_URL: str
    SUPABASE_PUBLIC_KEY: str
    SUPABASE_SECRET_KEY: str
    JWT_SECRET: str
    # Algorithme de chiffrement pour le JWT
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    class Config:
        env_file = ".env"

# Créer une instance de Settings pour accéder aux variables
settings = Settings()
