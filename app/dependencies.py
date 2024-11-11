from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer
from jose import JWTError, jwt
from app.core.config import settings
from app.models.user import UserRead
from app.services.user_service import get_user_by_id

oauth2_scheme = HTTPBearer()


def get_current_user(token: HTTPBearer = Depends(oauth2_scheme)) -> UserRead:
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
    )
    try:
        # Utilisez token.credentials pour obtenir la chaîne de token
        payload = jwt.decode(
            token.credentials, settings.JWT_SECRET, algorithms=[settings.ALGORITHM]
        )
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
    except JWTError:
        raise credentials_exception

    # Recherche de l'utilisateur par ID
    user = get_user_by_id(user_id)
    if user is None:
        raise credentials_exception
    return user
