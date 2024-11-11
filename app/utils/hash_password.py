"""
Utilitaires pour le hachage des mots de passe.

Ce module fournit des fonctions pour hacher et vérifier les mots de passe en utilisant bcrypt.
"""

import bcrypt


def get_password_hash(password: str) -> str:
    """
    Retourne le hachage du mot de passe en utilisant bcrypt.

    Args:
        password (str): Mot de passe en clair.

    Returns:
        str: Mot de passe haché.
    """

    # Générer un sel pour le hachage
    salt = bcrypt.gensalt()

    # Hacher le mot de passe avec le sel
    hashed_password = bcrypt.hashpw(password.encode("utf-8"), salt)

    # Retourner le mot de passe haché sous forme de chaîne
    return hashed_password.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Vérifie si le mot de passe en clair correspond au mot de passe haché.

    Args:
        plain_password (str): Mot de passe en clair.
        hashed_password (str): Mot de passe haché.

    Returns:
        bool: True si les mots de passe correspondent, False sinon.
    """

    # Vérifier le mot de passe en utilisant bcrypt
    return bcrypt.checkpw(
        plain_password.encode("utf-8"), hashed_password.encode("utf-8")
    )
