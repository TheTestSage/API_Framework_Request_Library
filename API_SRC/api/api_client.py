import requests
from API_SRC.config.config import BASE_URL


class APIClient:
    @staticmethod
    def get(endpoint, headers=None, params=None):
        return requests.get(f"{BASE_URL}{endpoint}", headers=headers, params=params)

    @staticmethod
    def post(endpoint, headers=None, json=None):
        return requests.post(f"{BASE_URL}{endpoint}", headers=headers, json=json)

    @staticmethod
    def put(endpoint, headers=None, json=None):
        return requests.put(f"{BASE_URL}{endpoint}", headers=headers, json=json)

    @staticmethod
    def delete(endpoint, headers=None):
        return requests.delete(f"{BASE_URL}{endpoint}", headers=headers)
