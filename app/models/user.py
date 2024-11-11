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
        from_attributes = True
