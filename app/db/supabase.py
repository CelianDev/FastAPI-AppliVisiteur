"""
Module pour la gestion du client Supabase.

Ce module fournit une fonction pour créer et récupérer une instance du client Supabase,
utilisée pour interagir avec la base de données.
"""

from supabase import create_client, Client
from app.core.config import settings

def get_supabase_client() -> Client:
    """
    Crée et retourne une instance du client Supabase.
    Utilise les paramètres de configuration pour initialiser le client.
    """

    # Créer le client Supabase avec l'URL et la clé secrète
    url: str = settings.SUPABASE_URL  # URL de l'instance Supabase
    key: str = settings.SUPABASE_SECRET_KEY  # Clé secrète pour Supabase
    supabase: Client = create_client(url, key)  # Création du client Supabase

    # Retourner le client Supabase
    return supabase
