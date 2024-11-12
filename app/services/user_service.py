"""
Services pour la gestion des utilisateurs.

Ce module fournit des fonctions pour récupérer, mettre à jour et supprimer des utilisateurs.
"""

from app.schemas.user import UserRead, UserUpdate
from app.db.supabase import get_supabase_client
from typing import Optional
from uuid import UUID
from app.utils.hash_password import get_password_hash
from fastapi import HTTPException

def get_user_by_id(user_id: UUID) -> Optional[UserRead]:
    """
    Récupère un utilisateur en fonction de son ID.

    Args:
        user_id (UUID): Identifiant unique de l'utilisateur.

    Returns:
        Optional[UserRead]: Les informations de l'utilisateur si trouvé, sinon None.

    Raises:
        HTTPException: Si l'utilisateur n'est pas trouvé.
    """

    # Récupérer le client Supabase
    supabase = get_supabase_client()

    # Récupérer l'utilisateur avec l'ID fourni
    response = (
        supabase.table("users").select("*").eq("id", str(user_id)).single().execute()
    )

    # Vérifier si l'utilisateur est trouvé
    if not response.data:
        # Lever une exception si l'utilisateur n'est pas trouvé
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")

    # Récupérer les données de l'utilisateur
    user_data = response.data

    # Retourner les informations de l'utilisateur
    return UserRead(**user_data)


# def update_user(user_id: UUID, user_update: UserUpdate) -> Optional[UserRead]:
#     """
#     Met à jour les informations d'un utilisateur.
#     Hache le mot de passe s'il est présent dans les données de mise à jour.
#     Retourne l'utilisateur mis à jour ou None en cas d'erreur.
#     """
#     supabase = get_supabase_client()
#     update_data = user_update.dict(exclude_unset=True)

#     # Hachage du mot de passe si présent
#     if "password" in update_data:
#         update_data["password"] = get_password_hash(update_data["password"])

#     response = (
#         supabase.table("users").update(update_data).eq("id", str(user_id)).execute()
#     )
#     if response.error or not response.data:
#         return None
#     user_data = response.data[0]
#     return UserRead(**user_data)


# def delete_user(user_id: UUID) -> bool:
#     """
#     Supprime un utilisateur en fonction de son ID.
#     Retourne True si la suppression a réussi, sinon False.
#     """
#     supabase = get_supabase_client()
#     response = supabase.table("users").delete().eq("id", str(user_id)).execute()
#     if response.error:
#         return False
#     return True
