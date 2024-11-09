# Structure du Projet FastAPI

Voici une description de l'architecture de votre projet FastAPI, expliquant le rôle de chaque dossier et fichier.

app/
├── __init__.py
├── main.py                # Point d'entrée principal de l'application FastAPI
│
├── core/
│   ├── __init__.py
│   └── config.py          # Configuration globale (variables d'environnement, secrets)
│
├── db/
│   ├── __init__.py
│   └── supabase.py        # Connexion et interactions avec Supabase
│
├── models/
│   ├── __init__.py
│   └── user.py            # Modèles de données pour les utilisateurs et autres entités
│
├── routers/
│   ├── __init__.py
│   ├── auth.py            # Routes pour l'authentification (connexion, inscription)
│   └── users.py           # Routes pour les opérations sur les utilisateurs
│
├── schemas/
│   ├── __init__.py
│   ├── auth.py            # Schémas pour l'authentification
│   └── user.py            # Schémas pour les données utilisateur
│
├── services/
│   ├── __init__.py
│   ├── auth_service.py    # Logique métier pour l'authentification
│   └── user_service.py    # Logique métier pour les utilisateurs
│
├── utils/
│   ├── __init__.py
│   └── helpers.py         # Fonctions utilitaires générales
│
└── dependencies.py        # Dépendances communes (ex: sécurité, base de données)


.env                       # Variables d'environnement sensibles
.env.example               # Exemple des variables d'environnement
.gitignore                 # Fichiers et dossiers ignorés par Git
.gitlab-ci.yml             # Configuration de GitLab CI/CD
ARCHITECTURE.md            # Documentation de l'architecture
openapi.json               # Documentation OpenAPI pour les endpoints
package.json               # Configuration npm pour des dépendances JS (optionnel)
Procfile                   # Configuration pour le déploiement sur Heroku
README.md                  # Documentation du projet
requirements.txt           # Liste des dépendances Python

# 📁 **Détails des Dossiers et Fichiers**

## **app/**

- **`__init__.py`** : Indique que ce dossier est un package Python.
- **`main.py`** : Point d'entrée principal de l'application où l'instance FastAPI est créée et les routes sont incluses.

---

## **core/**

- **`config.py`** : Gère la configuration globale de l'application, en chargeant les variables d'environnement (ex. : URL de Supabase, clés API, secrets).

---

## **db/**

- **`supabase.py`** : Gère la connexion à Supabase et fournit des fonctions pour interagir avec la base de données.

---

## **models/**

- **`user.py`** : Définit les modèles de données pour les utilisateurs. Vous pouvez ajouter d'autres fichiers pour d'autres entités à mesure que le projet grandit.

---

## **schemas/**

- **`auth.py`** : Définit les schémas Pydantic pour les opérations d'authentification (ex. : requêtes de connexion, réponses de tokens).
- **`user.py`** : Schémas pour les données utilisateur (ex. : création, lecture, mise à jour).

---

## **routers/**

- **`auth.py`** : Contient les routes liées à l'authentification, comme la connexion et l'inscription.
- **`users.py`** : Contient les routes pour les opérations CRUD sur les utilisateurs. D'autres fichiers peuvent être ajoutés pour d'autres fonctionnalités.

---

## **services/**

- **`auth_service.py`** : Contient la logique métier pour l'authentification, comme la validation des informations d'identification et la génération de tokens.
- **`user_service.py`** : Logique métier pour les opérations sur les utilisateurs.

---

## **utils/**

- **`helpers.py`** : Fonctions utilitaires qui peuvent être utilisées dans plusieurs parties de l'application.
- **`dependencies.py`** : Définit les dépendances communes qui peuvent être injectées dans les routes, comme les objets de sécurité ou de base de données.

---

# ✨ **Explication des Modifications**

- **Consolidation des Dossiers** : Regroupement des fichiers pour réduire la complexité et faciliter la navigation dans le projet.
- **Séparation des Préoccupations** : Isolation de la logique métier dans le dossier `services/` pour une meilleure maintenabilité.
- **Préparation pour l'Avenir** : Structure prête à accueillir de nouvelles fonctionnalités sans nécessiter de refonte majeure.
- **Simplification** : Élimination des dossiers redondants ou inutiles pour une architecture plus claire.
