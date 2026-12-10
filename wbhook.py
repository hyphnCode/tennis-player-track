import requests

class WbHook():

    wbh_url: str
    jsonParams: dict
    jsonResponse: dict

    def __init__(self, wbh_url: str, params: dict):
        self.wbh_url = wbh_url
        self.jsonParams = params
        self.jsonResponse = {}


    def start(self):
        response = requests.post(url=self.wbh_url, json=self.jsonParams)
        self.jsonResponse = response.json()

    def getStatusCode(self):
        return self.jsonResponse.get("statusCode", 0)


    def getJsonResponse(self):
        return self.jsonResponse