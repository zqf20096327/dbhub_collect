<div align="center">

# 📦 StockCRFFE

**Application web de gestion de stock avec alertes d'expiration**
*Produits · Alertes · Carnet journalier · Bons de livraison PDF · Historique des connexions*

![Django](https://img.shields.io/badge/Django-5.0-092E20?logo=django&logoColor=white)
![DRF](https://img.shields.io/badge/Django_REST_Framework-3.15-A30000)
![React](https://img.shields.io/badge/React-18-61DAFB?logo=react&logoColor=black)
![SQLite](https://img.shields.io/badge/DB-SQLite-003B57?logo=sqlite&logoColor=white)
![jsPDF](https://img.shields.io/badge/Export-PDF-red)
![Projet](https://img.shields.io/badge/PFA-2024--2025-gold)

</div>

---

## 📖 À propos

**StockCRFFE** est mon **Projet de Fin d'Année (PFA) 2024-2025**, réalisé lors d'un **stage d'été au CRFFE de Nabeul**. L'objectif : remplacer le suivi papier du stock par une application web simple, qui permet de **gérer les produits**, d'être **alerté avant leur péremption** et de **générer les documents administratifs** (carnet journalier, bons de livraison) en PDF.

L'application se compose d'une **API REST Django** et d'une **interface React**.

---

## ✨ Fonctionnalités

- 🔐 **Authentification par numéro de CIN** : création de compte et connexion depuis la page d'accueil
- 📦 **Gestion des produits** (CRUD complet) : référence, nom, quantité, prix, date d'expiration
- ⚠️ **Alertes d'expiration** : liste automatique des produits **déjà expirés** ou **expirant dans les 30 jours**
- 📒 **Carnet journalier** : saisie des entrées et sorties de produits (quantité, dates, prix d'achat, raison de sortie, quantité restante, service bénéficiaire) avec **export PDF** au format paysage
- 🧾 **Bons de livraison** : formulaire (numéro, date, bénéficiaire, département, tableau de produits) avec **export PDF** incluant le logo et l'espace de signature
- 🕘 **Historique des connexions** consultable **par date**
- 🛠️ **Interface d'administration** Django (`/admin`)

---

## 🏗️ Architecture

```mermaid
flowchart LR
    subgraph Front["Frontend : React 18 (:3000)"]
        H[Accueil<br/>connexion · inscription]
        D[Tableau de bord]
        P[Produits]
        A[Alertes]
        C[Carnet journalier]
        B[Bons de livraison]
        L[Historique]
        H --> D
        D --> P & A & C & B & L
    end
    subgraph Back["Backend : Django 5 + DRF (:8000)"]
        API[API REST<br/>app inventory]
    end
    DB[(SQLite)]
    P & A & L & H -- "Axios · JSON" --> API
    API --> DB
    C & B -. "jsPDF (côté navigateur)" .-> PDF[(Fichiers PDF)]
```

### Modèle de données

```mermaid
erDiagram
    CUSTOMUSER {
        string cin UK "8 caractères"
        string password "haché"
        bool is_active
        bool is_staff
    }
    PRODUCT {
        string reference
        string name
        int quantity
        decimal price
        date expiry_date
    }
    LOGINHISTORY {
        string cin
        datetime login_time
    }
    CUSTOMUSER ||--o{ LOGINHISTORY : "une entrée par connexion"
```

---

## 🔌 API REST

| Méthode | Route | Description |
|---|---|---|
| `GET` `POST` | `/api/products/` | Lister / créer des produits |
| `GET` `PUT` `PATCH` `DELETE` | `/api/products/{id}/` | Consulter / modifier / supprimer un produit |
| `GET` | `/api/alerts/` | Produits expirés ou expirant sous 30 jours |
| `POST` | `/api/register/` | Création de compte (`cin`, `password`) |
| `POST` | `/api/login/` | Connexion (`cin`, `password`), enregistre l'historique |
| `GET` | `/api/login-history/?date=AAAA-MM-JJ` | Connexions d'une date donnée |

---

## 📁 Structure du projet

```
StockCRFFE/
├── backend/                      # API Django
│   ├── manage.py
│   ├── requirements.txt
│   ├── backendapp/               #   configuration du projet (settings, urls)
│   └── inventory/                #   application métier
│       ├── models.py             #     CustomUser · Product · LoginHistory
│       ├── serializers.py
│       ├── views.py              #     produits, alertes, login, historique
│       ├── urls.py
│       └── migrations/
└── frontend/                     # Application React
    ├── package.json
    ├── public/
    └── src/
        ├── App.js                #   routes
        ├── components/           #   Home, Login, Dashboard, Products, Alerts,
        │                         #   CarnetQuotidien, DeliveryNoteForm, LoginHistory
        └── images/
```

---

## 🛠️ Stack technique

| Couche | Technologies |
|---|---|
| Backend | Python, Django 5.0, Django REST Framework 3.15, django-cors-headers |
| Base de données | SQLite |
| Frontend | React 18, React Router 6, Axios |
| Export PDF | jsPDF, jspdf-autotable (génération côté navigateur) |

---

## 🚀 Installation et lancement

### Prérequis
- **Python 3.10+**
- **Node.js 18+** et npm

### 1. Cloner le dépôt

```bash
git clone https://github.com/ichaima/StockCRFFE.git
cd StockCRFFE
```

### 2. Backend

```bash
cd backend
python -m venv venv
source venv/Scripts/activate      # Windows (Git Bash) ; Linux/macOS : source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

L'API est disponible sur **http://127.0.0.1:8000/api/**. Pour accéder à l'interface d'administration, créez un super-utilisateur (le CIN sert d'identifiant) :

```bash
python manage.py createsuperuser
```

### 3. Frontend

Dans un second terminal :

```bash
cd frontend
npm install
npm start
```

Ouvrir **http://localhost:3000**, créer un compte avec un CIN de 8 chiffres et un mot de passe, puis se connecter.

### Configuration (optionnelle)

| Variable d'environnement | Rôle | Valeur par défaut |
|---|---|---|
| `DJANGO_SECRET_KEY` | Clé secrète Django | clé de développement |
| `DJANGO_DEBUG` | Mode debug (`True` / `False`) | `True` |
| `DJANGO_ALLOWED_HOSTS` | Hôtes autorisés, séparés par des virgules | vide |

> 🔒 Les valeurs par défaut sont réservées au développement local. Définissez ces variables avant tout déploiement.

---

## ⚠️ Limites actuelles

Ce projet est un **prototype réalisé en stage**. Avant une mise en production, il faudrait notamment :

- **protéger l'API** : les routes `/api/products/`, `/api/alerts/` et `/api/login-history/` n'exigent pas d'authentification pour le moment ;
- **protéger les routes du tableau de bord côté React** (aucune garde de route n'est en place) ;
- faire retourner à `/api/login/` un code HTTP d'erreur (401) en cas d'identifiants invalides, au lieu d'un code 200 ;
- remplacer l'adresse de l'API écrite en dur (`http://127.0.0.1:8000`) par une variable d'environnement.

---

## 🗺️ Perspectives d'évolution

- [ ] Authentification par jetons (JWT) et permissions par rôle (administrateur, magasinier)
- [ ] Garde de routes dans React et variable `REACT_APP_API_URL`
- [ ] Notifications par e-mail pour les produits proches de l'expiration
- [ ] Export Excel et statistiques de stock (tableaux de bord graphiques)
- [ ] Tests automatisés (Django `TestCase`, React Testing Library)
- [ ] Base PostgreSQL et déploiement avec Docker

---

## 📝 Remarque

Le logo et les coordonnées du **CRFFE de Nabeul** présents dans l'interface appartiennent à l'organisme d'accueil du stage.

---

## 👩‍💻 Auteure

**Chaima Baraket**, Projet de Fin d'Année 2024-2025, ISTIC Borj Cédria
Stage d'été : CRFFE de Nabeul 
🔗 [GitHub : @ichaima](https://github.com/ichaima) · [LinkedIn](https://www.linkedin.com/in/chaimabaraket/)

---

<div align="center">

⭐ Si ce projet vous plaît, n'hésitez pas à lui laisser une étoile !

</div>
