# Update Reference 19-101

Ce projet automatise la mise à jour des configurations produits pour les ateliers Saxoprint (Atelier 19) et Saxoprint Seren (Atelier 101) via une API.

## 🛠 Problématiques Métier & Solutions

Le script gère intelligemment des situations métier critiques rencontrées en production :

### 1. Gestion des Finitions (ID 35)
*   **Problème** : Pour certains produits, la valeur standard `297` (signifiant "Sans Finition") n'est plus acceptée pour certains produits par l'API, provoquant des erreurs ou des blocages.
*   **Solution** : Le script détecte la présence de `"35":297` et la force à `"35":0`. La valeur `0` est utilisée comme valeur de secours/défaut acceptée par l'API pour assurer la validité du JSON.

### 2. Ruptures de Stock Papier FSC (ID 8)
*   **Problème** : Les ruptures de stock sur le papier 90g mat labellisé FSC (ID `1623`) empêchent la création ou la mise à jour des produits.
*   **Solution** : Le script remplace automatiquement l'ID `1623` par l'ID `93` (90g mat normal), permettant de maintenir la production sans intervention manuelle sur chaque référence.

## 🚀 Fonctionnement
1.  **Lecture CSV** : Le script lit les références (set_id) depuis un fichier `flyer.csv`.
2.  **Double Analyse** : Pour chaque référence, il interroge les deux ateliers (19 et 101).
3.  **Correction Conditionnelle** : Il applique les remplacements nécessaires uniquement si les IDs problématiques sont détectés.
4.  **Mise à jour API** : Envoie les nouveaux JSON de configuration par requête `PUT`.

## 📦 Installation
```bash
pip install -r requirements.txt
```

## 🔑 Configuration
Le script utilise un module `login_ing.py` pour récupérer les accès API. Assurez-vous d'avoir ce module disponible dans votre environnement.
