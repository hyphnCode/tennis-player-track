import os
import dotenv
import requests

# Gestionnaire des appels web_hook n8n

class WbHook():

    wbh_url: str
    jsonParams: dict
    jsonResponse: dict
    

    def __init__(self, params: dict, isPublished: bool = False):
        dotenv.load_dotenv()
        if isPublished:
            self.wbh_url =  os.getenv("N8N_PROD_URL")
        else:
            self.wbh_url = os.getenv("N8N_RE7_URL")

        self.jsonParams = params
        self.jsonResponse = {}


    def start(self):
        response = requests.post(url=self.wbh_url, json=self.jsonParams)
        self.jsonResponse = response.json()

    def getStatusCode(self):
        return self.jsonResponse.get("statusCode", 0)


    def getJsonResponse(self):
        return self.jsonResponse