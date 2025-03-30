"""
Services pour la gestion des comptes-rendus.

Ce module fournit des fonctions pour créer, récupérer, mettre à jour et supprimer des comptes-rendus,
ainsi que gérer les relations avec les visiteurs et les médicaments.
"""

from app.schemas.rapport import RapportCreate, RapportRead, RapportMedicamentRead
from app.schemas.medicament import MedicamentRead
from app.services.medicament_service import get_medicament_by_id
from app.db.supabase import get_supabase_client
from uuid import UUID
from fastapi import HTTPException
from typing import List, Optional


def create_rapport(rapport: RapportCreate) -> RapportRead:
    """
    Crée un nouveau compte-rendu avec ses médicaments associés.

    Args:
        rapport (RapportCreate): Les données du compte-rendu à créer.

    Returns:
        RapportRead: Le compte-rendu créé.
    """
    supabase = get_supabase_client()

    # 1. Créer le compte-rendu dans la table Compte_Rendu
    response = (
        supabase.table("Compte_Rendu")
        .insert(
            {
                "date_visite": rapport.date_visite.isoformat(),
                "bilan": rapport.bilan,
                "motif": rapport.motif,
                "praticien": rapport.praticien,
                "date_enregistrement": "now()",  # Date d'enregistrement automatique
            }
        )
        .execute()
    )

    if not response.data:
        raise HTTPException(
            status_code=500, detail="Erreur lors de la création du compte-rendu"
        )

    rapport_id = response.data[0]["id"]

    # 2. Créer la relation visiteur dans Compte_Rendu_Visiteur
    supabase.table("Compte_Rendu_Visiteur").insert(
        {"id_compte_rendu": rapport_id, "uuid_visiteur": str(rapport.uuid_visiteur)}
    ).execute()

    # 3. Insérer les médicaments associés dans Compte_Rendu_Medicament
    if rapport.medicaments:
        medicament_entries = [
            {
                "id_compte_rendu": rapport_id,
                "id_medicament": med["id_medicament"],
                "quantite": med["quantite"],
                "presenter": med["presenter"],
            }
            for med in rapport.medicaments
        ]
        supabase.table("Compte_Rendu_Medicament").insert(medicament_entries).execute()

    # 4. Retourner le compte-rendu créé
    return get_rapport_by_id(rapport_id)


def get_rapport_by_id(rapport_id: int) -> RapportRead:
    """
    Récupère un compte-rendu en fonction de son ID avec les médicaments associés.

    Args:
        rapport_id (int): Identifiant du compte-rendu.

    Returns:
        RapportRead: Le compte-rendu avec ses médicaments associés.

    Raises:
        HTTPException: Si le compte-rendu n'est pas trouvé.
    """
    supabase = get_supabase_client()

    # Récupérer les données du compte-rendu
    response = (
        supabase.table("Compte_Rendu")
        .select("*")
        .eq("id", rapport_id)
        .single()
        .execute()
    )

    if not response.data:
        raise HTTPException(status_code=404, detail="Compte-rendu non trouvé")

    rapport_data = response.data

    # Récupérer l'uuid_visiteur depuis Compte_Rendu_Visiteur
    visiteur_response = (
        supabase.table("Compte_Rendu_Visiteur")
        .select("uuid_visiteur")
        .eq("id_compte_rendu", rapport_id)
        .single()
        .execute()
    )

    if not visiteur_response.data:
        raise HTTPException(
            status_code=404, detail="Visiteur du compte-rendu non trouvé"
        )

    rapport_data["uuid_visiteur"] = visiteur_response.data["uuid_visiteur"]

    # Récupérer les médicaments associés
    medicament_response = (
        supabase.table("Compte_Rendu_Medicament")
        .select("id_medicament, quantite, presenter")
        .eq("id_compte_rendu", rapport_id)
        .execute()
    )

    praticien_response = (
        supabase.table("Praticien")
        .select("nom, prenom, specialite")
        .eq("id", rapport_data["praticien"])
        .single()
        .execute()
    )

    rapport_data["praticien"] = {
        "id": rapport_data["praticien"],
        "nom": praticien_response.data["nom"],
        "prenom": praticien_response.data["prenom"],
        "specialite": praticien_response.data["specialite"],
    }

    medicament_list = []
    for entry in medicament_response.data:
        medicament_details = (
            supabase.table("Medicament")
            .select("nom_commercial")
            .eq("id", entry["id_medicament"])
            .single()
            .execute()
        )

        if medicament_details.data:
            medicament_list.append(
                RapportMedicamentRead(
                    **get_medicament_by_id(entry["id_medicament"]).model_dump(),
                    quantite=entry["quantite"],
                    presenter=entry["presenter"],
                )
            )

    rapport_data["medicaments"] = medicament_list

    return RapportRead(**rapport_data)


def fetch_rapport_by_visiteur_uuid(uuid_visiteur: UUID) -> List[RapportRead]:
    """
    Récupère tous les comptes-rendus d'un visiteur.

    Args:
        uuid_visiteur (UUID): Identifiant de l'utilisateur visiteur.

    Returns:
        List[RapportRead]: Liste des comptes-rendus du visiteur.
    """
    supabase = get_supabase_client()

    # Récupérer les ID des comptes-rendus du visiteur
    rapport_ids = (
        supabase.table("Compte_Rendu_Visiteur")
        .select("id_compte_rendu")
        .eq("uuid_visiteur", str(uuid_visiteur))
        .execute()
    )

    if not rapport_ids.data:
        raise HTTPException(
            status_code=404, detail="Aucun compte-rendu trouvé pour ce visiteur"
        )

    rapport_list = []
    for entry in rapport_ids.data:
        rapport_list.append(get_rapport_by_id(entry["id_compte_rendu"]))

    return rapport_list


# def delete_rapport(rapport_id: int) -> None:
#     """
#     Supprime un compte-rendu et ses relations.

#     Args:
#         rapport_id (int): Identifiant du compte-rendu.

#     Raises:
#         HTTPException: Si la suppression échoue.
#     """
#     supabase = get_supabase_client()

#     # Supprimer les relations dans Compte_Rendu_Visiteur
#     supabase.table("Compte_Rendu_Visiteur").delete().eq("id_compte_rendu", rapport_id).execute()

#     # Supprimer les relations dans Compte_Rendu_Medicament
#     supabase.table("Compte_Rendu_Medicament").delete().eq("id_compte_rendu", rapport_id).execute()

#     # Supprimer le compte-rendu lui-même
#     response = supabase.table("Compte_Rendu").delete().eq("id", rapport_id).execute()

#     if not response.data:
#         raise HTTPException(status_code=404, detail="Compte-rendu non trouvé ou déjà supprimé")
