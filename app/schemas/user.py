# app/schemas/user.py

from pydantic import BaseModel, EmailStr
from typing import Optional
from uuid import UUID
from datetime import datetime


class UserBase(BaseModel):
    email: EmailStr
    access_role: int


class UserCreate(UserBase):
    password: str  # Le mot de passe sera haché avant d'être stocké


class UserRead(UserBase):
    id: UUID
    created_at: datetime

    class Config:
        orm_mode = True


# TODO : Ajouter une classe UserUpdate pour permettre la mise à jour des utilisateurs
# class UserUpdate(BaseModel):
#     email: Optional[EmailStr] = None
#     password: Optional[str] = None  # Si vous permettez la mise à jour du mot de passe
#     access_role: Optional[int] = None
