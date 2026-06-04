# Workout Tracker 🏃‍♂️

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![NLP](https://img.shields.io/badge/API-Nutritionix%20(NLP)-green.svg)
![Google Sheets](https://img.shields.io/badge/Storage-Google%20Sheets-orange.svg)
![License](https://img.shields.io/badge/License-MIT-lightgrey.svg)

> **Suivi d'exercices intelligent** utilisant le traitement du langage naturel (NLP) pour enregistrer vos séances de sport directement dans un Google Sheet via une simple phrase.

## 🎯 Objectif du projet

Ce projet démontre des compétences en intégration d'APIs et en automatisation :
- **Traitement du Langage Naturel (NLP)** : Utilisation de l'API Nutritionix pour convertir des phrases (ex: "I ran 5km") en données structurées.
- **Automatisation Google Sheets** : Intégration de l'API Sheety pour la persistence des données sans base de données SQL.
- **Gestion de la Sécurité** : Utilisation de variables d'environnement (.env) pour protéger les clés API et les tokens.
- **Architecture Propre** : Refactorisation en programmation orientée objet (POO) pour une meilleure maintenance.

## ✨ Fonctionnalités

- 🗣️ **NLP Input** : Entrez vos exercices en langage naturel (ex: "Swam for 1 hour and cycled for 20 minutes").
- 🔥 **Calcul de Calories** : Récupération automatique de la durée et des calories brûlées.
- 📅 **Horodatage Automatique** : Enregistrement de la date et de l'heure précise de la séance.
- 📑 **Google Sheets Sync** : Mise à jour en temps réel d'un tableau de suivi en ligne.
- 🛡️ **Auth Sécurisée** : Support de l'authentification par Bearer Token pour Sheety.

## 🛠️ Technologies

- **Python 3.8+**
- **Requests** (Communications HTTP)
- **Python-dotenv** (Gestion des secrets)
- **Nutritionix API** (NLP & Fitness data)
- **Sheety API** (Google Sheets interface)

## 🚀 Installation

### Prérequis
- Un compte [Nutritionix API](https://developer.nutritionix.com/) (App ID & API Key).
- Un projet [Sheety](https://sheety.co/) lié à un Google Sheet.
- Python 3 installé.

### Configuration
1. Clonez le dépôt.
2. Créez un fichier `.env` à la racine :
```env
APP_ID=votre_app_id
API_KEY=votre_api_key
TOKEN=Bearer votre_token_sheety
SHEET_ENDPOINT=votre_url_sheety
```

### Lancement
```bash
# Installer les dépendances
pip install -r requirements.txt

# Lancer l'application
python src/main.py
```

## 📖 Comment utiliser ?

1. Lancez le script.
2. À l'invite "Tell me which exercises you did today:", tapez votre activité en anglais.
3. Le script analyse votre phrase et ajoute une ligne pour chaque exercice identifié dans votre Google Sheet.

## 🧠 Compétences démontrées

- **Consommation d'APIs REST multiples** : Orchestration de flux de données entre deux services tiers.
- **Authentification API** : Gestion des headers personnalisés (x-app-id, Authorization).
- **Formatage de données** : Utilisation de `strftime` pour les dates et manipulation de dictionnaires complexes.
- **Clean Code** : Typage statique (`Type Hints`) et documentation complète.

## 🏗️ Architecture du projet

```text
workout_tracker/
├── src/
│   └── main.py          # Logique principale (POO)
├── .env                 # Variables d'environnement (non inclut dans git)
├── .gitignore           # Protection des secrets
├── requirements.txt
├── LICENSE
└── README.md
```

## 📄 License

MIT License - Voir LICENSE

## 📧 Contact

**Adamou**  
📧 adam00soumana@gmail.com  
🔗 [LinkedIn](https://www.linkedin.com/in/adamou-soumana-a6537a346/)  
🌐 [Portfolio](https://adamou-portfolio.onrender.com/)
