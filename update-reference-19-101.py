import requests
import time
import csv
import sys
import os
from datetime import datetime
import json
from login_ing import get_login 

# Récupération des identifiants de connexion (API Key et Bearer Token) via le module centralisé
headers = get_login()
if headers is None:
    # Si l'authentification échoue, on affiche un message et on arrête le script
    input("Problème de login. Appuyez sur Entrée pour quitter...")
    sys.exit()

file_csv = "flyer.csv"

headers.update({'Content-Type': 'application/json'})


list_references = []

# Lecture du fichier CSV contenant les références à mettre à jour
with open(file_csv, mode='r', encoding='utf-8') as csvfile:
    csv_reader = csv.DictReader(csvfile)
    for row in csv_reader:
        ref = row['set_id']
        list_references.append(ref)

product_list_references = []
for reference in list_references:

    # Récupération des données pour les deux plateformes (Atelier 19 et Atelier 101)
    url_reference = f"https://api.imprimerie-europeenne.com/v1/workshop/saxoprint-products?page=1&limit=25&order=set_id&search={reference}"
    url_reference2 = f"https://api.imprimerie-europeenne.com/v1/workshop/saxoprint-seren-products?page=1&limit=25&order=set_id&search={reference}"
    
    response_product = requests.get(url_reference, headers=headers)
    response_product2 = requests.get(url_reference2, headers=headers)
    
    # On récupère le premier élément des données reçues
    response_product_data = response_product.json()["data"][0]
    response_product_data2 = response_product2.json()["data"][0]
    
    # --- Traitement pour Atelier 19 ---
    if '"35":297' in response_product_data['configuration']:
        # Règle métier : La valeur 297 (sans finition) peut poser problème sur certains produits.
        # On force le passage à 0 qui est accepté par l'API comme valeur par défaut/secours.
        configuration = response_product_data['configuration'].replace('"35":297', '"35":0')
        url_update = f"https://api.imprimerie-europeenne.com/v1/workshop/saxoprint-products/{reference}"
        print(f"Mise à jour Atelier 19 (Correction 35:297 -> 0) : {ref}")
        requests.put(url_update, headers=headers, data=json.dumps({"configuration": configuration}))
        
    elif '"8":1623' in response_product_data['configuration']:
        # Règle métier : rupture de stock papier 90g mat FSC (1623).
        # On remplace par le 90g mat normal (93).
        configuration = response_product_data['configuration'].replace('"8":1623', '"8":93')
        url_update = f"https://api.imprimerie-europeenne.com/v1/workshop/saxoprint-products/{reference}"
        print(f"Mise à jour Atelier 19 (Papier FSC -> Normal) : {ref}")
        requests.put(url_update, headers=headers, data=json.dumps({"configuration": configuration}))

    # --- Traitement pour Atelier 101 ---
    if '"35":297' in response_product_data2['configuration']:
        # Application de la même règle métier pour l'Atelier 101
        configuration2 = response_product_data2['configuration'].replace('"35":297', '"35":0')
        url_update2 = f"https://api.imprimerie-europeenne.com/v1/workshop/saxoprint-seren-products/{reference}"
        print(f"Mise à jour Atelier 101 (Correction 35:297 -> 0) : {ref}")
        requests.put(url_update2, headers=headers, data=json.dumps({"configuration": configuration2}))
        
    elif '"8":1623' in response_product_data2['configuration']:
        # Règle métier : rupture de stock papier 90g mat FSC (1623) pour l'Atelier 101.
        configuration2 = response_product_data2['configuration'].replace('"8":1623', '"8":93')
        url_update2 = f"https://api.imprimerie-europeenne.com/v1/workshop/saxoprint-seren-products/{reference}"
        print(f"Mise à jour Atelier 101 (Papier FSC -> Normal) : {ref}")
        requests.put(url_update2, headers=headers, data=json.dumps({"configuration": configuration2}))

        
