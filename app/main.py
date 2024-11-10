from fastapi import FastAPI
from app.routers import auth, users

app = FastAPI()

# Inclusion des routeurs d'authentification et protégés
app.include_router(auth.router)
app.include_router(users.router)

@app.get("/")
async def root():
    """
    Endpoint racine pour vérifier que l'API fonctionne.
    """
    return {"message": "Hello, World!"}
