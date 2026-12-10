import os
import dotenv
import requests
import json

# Objet de gestion des appels API vers Rapid API
# pour la récupération des données actuelles sur des joueurs de tennis
# et leur classement. 
# La clé API s'obtient en s'inscirivant sur https://rapidapi.com/hub
# Puis s'abonner à "Tennis API - ATP WTA ITF" 
# Consulter la doc pour plus d'informations


class RapidAPI():

    ATP_URL = "https://tennis-api-atp-wta-itf.p.rapidapi.com/tennis/v2/atp/ranking/singles"
    HOST = "tennis-api-atp-wta-itf.p.rapidapi.com"
    PAGE_LIMIT = 500
    apiKey : str
    number_of_players : int
    players : list

    #Constructeur
    def __init__(self, nb_of_players : int = 10):
        dotenv.load_dotenv()
        self.apiKey = os.getenv("RAPID_API_KEY")
        self.number_of_players = nb_of_players
        self.players = []


    # Definition des la liste des joueurs
    # à partir de l'api
    def definePlayers(self):

        headers = {
            "accept": "application/json",
            "X-RapidAPI-Key": self.apiKey,
            "X-RapidAPI-Host": self.HOST
        }

        page = 1
    
        while True:

            remaining = self.number_of_players - len(self.players)

            params={
                "page" : page,
                "pageSize": min(remaining, self.PAGE_LIMIT)
            }

            response = requests.get(url=self.ATP_URL, headers=headers, params=params)
            
            if response.status_code != 200:
                raise Exception(response.text)

            data = response.json()
            
            self.players.extend(str(player["position"]) + 
                                    ". " + player["player"]["name"] + 
                                    " (" + player["player"]["country"]["acronym"] + ")" 
                                    for player in data["data"])

            if (len(self.players) >= self.number_of_players) or (not data["hasNextPage"]):
                break

            page += 1

        self.players = self.players[:self.number_of_players]



    
    def getPlayers(self):
        if not self.players:
            self.definePlayers()
        return self.players


