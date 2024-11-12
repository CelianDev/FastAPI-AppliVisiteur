"""
Point d'entrée principal de l'application FastAPI.

Ce module initialise l'application et inclut les routeurs définis.
"""

from fastapi import FastAPI
from app.routers import auth, users

# Créer une instance de l'application FastAPI
app = FastAPI()

# Inclusion des routeurs d'authentification et des routes protégées
app.include_router(auth.router)
app.include_router(users.router)

@app.get("/")
async def root():
    """
    Endpoint racine pour vérifier que l'API fonctionne.

    Returns:
        dict: Message de bienvenue.
    """
    # Retourner un message simple pour confirmer le fonctionnement de l'API
    return {"message": "Hello, World!"}
