# config.py
from pydantic import BaseSettings
from dotenv import load_dotenv
import os

# Charger les variables d’environnement depuis le fichier .env
load_dotenv()

class Settings(BaseSettings):
    database_url: str
    secret_key: str
    debug: bool = False

    class Config:
        env_file = ".env"

# Créer une instance de Settings pour accéder aux variables
settings = Settings()
