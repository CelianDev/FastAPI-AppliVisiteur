# API REST - Application Visiteur Médical

> **Projet académique BTS SIO SLAM - Centre de formation en alternance**

API REST développée avec FastAPI pour une application mobile Flutter de gestion des visites médicales. Ce projet fait partie du cursus BTS Services Informatiques aux Organisations, spécialité Solutions Logicielles et Applications Métiers.

## 📋 Description du projet

Cette API REST permet la gestion complète d'une application de visiteur médical comprenant :
- **Authentification JWT** des utilisateurs
- **Gestion des praticiens** et leurs informations
- **Catalogue des médicaments** avec détails complets
- **Système de rapports** de visite
- **Gestion des utilisateurs** et profils

Développée dans le cadre de la formation BTS SIO SLAM, cette API constitue le backend d'une solution complète incluant une application mobile Flutter.

## 🚀 Technologies utilisées

- **FastAPI** - Framework web moderne et performant
- **Supabase** - Base de données PostgreSQL cloud
- **Pydantic** - Validation des données et sérialisation
- **JWT** - Authentification sécurisée
- **Python 3.12** - Langage de programmation

## 📁 Architecture du projet

```
app/
├── core/           # Configuration et paramètres
├── db/             # Connexion base de données
├── routers/        # Endpoints de l'API
├── schemas/        # Modèles Pydantic
├── services/       # Logique métier
└── utils/          # Utilitaires et helpers
```

## 🛠️ Installation et déploiement

### Prérequis
- Python 3.12+
- Compte Supabase
- pip ou pipenv

### Installation locale

1. **Cloner le projet**
```bash
git clone https://github.com/votre-username/fastapi-visiteur-medical.git
cd fastapi-visiteur-medical
```

2. **Installer les dépendances**
```bash
pip install -r requirements.txt
```

3. **Configuration des variables d'environnement**
```bash
cp .env.example .env
# Renseigner vos clés Supabase dans le fichier .env
```

4. **Lancer l'application**
```bash
python -m uvicorn app.main:app --reload
```

L'API sera accessible sur `http://localhost:8000`

### Documentation API
- Swagger UI : `http://localhost:8000/docs`
- ReDoc : `http://localhost:8000/redoc`

## 🔗 Endpoints principaux

### Authentification
- `POST /auth/login` - Connexion utilisateur
- `POST /auth/register` - Inscription utilisateur

### Praticiens
- `GET /praticiens` - Liste des praticiens
- `GET /praticiens/{id}` - Détails d'un praticien

### Médicaments
- `GET /medicaments` - Catalogue des médicaments
- `GET /medicaments/{id}` - Détails d'un médicament

### Rapports
- `GET /rapports` - Liste des rapports de visite
- `POST /rapports` - Créer un nouveau rapport

## 👨‍🎓 Contexte pédagogique

**Formation :** BTS SIO SLAM (Services Informatiques aux Organisations - Solutions Logicielles et Applications Métiers)

**Compétences développées :**
- Développement d'API REST avec FastAPI
- Architecture MVC et séparation des préoccupations
- Gestion de base de données avec ORM
- Authentification et sécurisation d'API
- Documentation technique et déploiement

**Objectifs du projet :**
- Concevoir et développer une solution logicielle complète
- Mettre en œuvre les bonnes pratiques de développement
- Assurer la sécurité et la performance d'une API
- Documenter et présenter une solution technique

## 🔒 Sécurité

- Authentification JWT avec expiration
- Hachage sécurisé des mots de passe
- Variables d'environnement pour les données sensibles
- Validation stricte des entrées avec Pydantic

## 📱 Application mobile associée

Cette API est conçue pour fonctionner avec une application mobile Flutter permettant aux visiteurs médicaux de :
- Consulter les informations des praticiens
- Accéder au catalogue des médicaments
- Rédiger et envoyer des rapports de visite
- Gérer leur profil utilisateur

## 📧 Contact

Projet réalisé dans le cadre de la formation BTS SIO SLAM en centre d'alternance.

---
*Ce projet est à des fins pédagogiques et de démonstration des compétences acquises en formation.*