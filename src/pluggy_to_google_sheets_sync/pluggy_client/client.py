import requests

class PluggyClient:
    """Pluggy Client."""

    def __init__(self, client_id, client_secret):
        self._base_api_url = "https://api.pluggy.ai"
        self._client_id = client_id
        self._client_secret = client_secret

    def _get_api_key(self):
        response = requests.get(
            f"{self._base_api_url}/auth",
            json={
                "clientId": self._client_id,
                "clientSecret": self._client_secret
            }
        )
        self._api_key = response.json()["apiKey"]

    def _list_transactions(self, accountId: str, dateFrom: str, dateTo: str) -> list[dict]:
        next = -1
        results = []
        while next is not None:
            response = requests.get(
                f"{self._base_api_url}/v2/transactions",
                params={
                    "accountId": accountId,
                    "dateFrom": dateFrom,
                    "dateTo": dateTo
                }
            )
            j = response.json()
            results.extend(["results"])
            next = j["next"]
        return results
