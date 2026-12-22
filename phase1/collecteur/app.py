import os
import requests
import psycopg

# 1. Récupérer la dernière valeur FRED (comme avant)
parametres = {
    "series_id": "DGS10",
    "api_key": os.environ["FRED_API_KEY"],
    "file_type": "json",
    "sort_order": "desc",
    "limit": 1,
}
reponse = requests.get("https://api.stlouisfed.org/fred/series/observations", params=parametres)
derniere = reponse.json()["observations"][0]

# 2. Se connecter à la base
connexion = psycopg.connect(
    host="db",
    dbname="macro",
    user="collecteur",
    password=os.environ["POSTGRES_PASSWORD"],
)

# 3. Créer la table si besoin, puis insérer la valeur
with connexion:
    connexion.execute("""
        CREATE TABLE IF NOT EXISTS taux (
            date   DATE PRIMARY KEY,
            serie  TEXT,
            valeur NUMERIC
        )
    """)
    connexion.execute(
        "INSERT INTO taux (date, serie, valeur) VALUES (%s, %s, %s) ON CONFLICT (date) DO NOTHING",
        (derniere["date"], "DGS10", derniere["value"]),
    )

print("Enregistré :", derniere["date"], derniere["value"])