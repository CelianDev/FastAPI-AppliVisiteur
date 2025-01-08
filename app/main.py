"""
Point d'entrée principal de l'application FastAPI.

Ce module initialise l'application et inclut les routeurs définis.
"""

from fastapi import FastAPI
from app.routers import auth, users, rapports, medicaments, praticiens # Importation des routeurs

# Créer une instance de l'application FastAPI
app = FastAPI()

# Inclusion des routeurs d'authentification, des utilisateurs et des comptes-rendus
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(rapports.router)
app.include_router(medicaments.router)
app.include_router(praticiens.router)

@app.get("/")
async def root():
    """
    Endpoint racine pour vérifier que l'API fonctionne.

    Returns:
        dict: Message de bienvenue.
    """
    return {"message": "Hello, World! L'API est fonctionnelle."}
