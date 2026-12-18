import os
import requests

cle = os.environ["FRED_API_KEY"]

url = "https://api.stlouisfed.org/fred/series/observations"
parametres = {
    "series_id": "DGS10",
    "api_key": cle,
    "file_type": "json",
    "sort_order": "desc",
    "limit": 1,
}

reponse = requests.get(url, params=parametres)
derniere = reponse.json()["observations"][0]
print("Taux 10 ans US au", derniere["date"], ":", derniere["value"], "%")