import requests

reponse = requests.get("https://api.github.com")
print("Code de réponse :", reponse.status_code)