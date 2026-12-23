import requests

from pluggy_to_google_sheets_sync.pluggy_client.model import PluggyTransaction


class PluggyClient:
    """Pluggy Client."""

    def __init__(self, client_id, client_secret):
        self._base_api_url = "https://api.pluggy.ai"
        self._client_id = client_id
        self._client_secret = client_secret
        self._get_api_key()

    def _get_api_key(self):
        response = requests.post(
            f"{self._base_api_url}/auth",
            json={"clientId": self._client_id, "clientSecret": self._client_secret},
        )
        j = response.json()
        print(j)
        self._api_key = j["apiKey"]

    def list_transactions(
        self, accountId: str, dateFrom: str, dateTo: str
    ) -> list[PluggyTransaction]:
        next = -1
        results = []
        while next is not None:
            response = requests.get(
                f"{self._base_api_url}/v2/transactions",
                params={"accountId": accountId, "dateFrom": dateFrom, "dateTo": dateTo},
                headers={"X-API-KEY": self._api_key},
            )
            j = response.json()
            print(j)
            results.extend(j["results"])
            next = j.get("next")
        print("Retrieved results", results)
        return [PluggyTransaction(**result) for result in results]
