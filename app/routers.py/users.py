from fastapi import APIRouter, Depends
from app.dependencies import get_current_user
from app.models.user import UserRead

router = APIRouter(prefix="/protected", tags=["protected"])


@router.get("/me", response_model=UserRead)
def read_current_user(current_user: UserRead = Depends(get_current_user)):
    """
    Endpoint protégé pour récupérer les informations de l'utilisateur authentifié.
    Nécessite un token JWT valide.
    """
    return current_user
