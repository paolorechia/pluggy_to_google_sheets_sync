import os
import dotenv
from pluggy_to_google_sheets_sync.pluggy_client.client import PluggyClient


if __name__ == "__main__":
    dotenv.load_dotenv()

    pluggy_client = PluggyClient(
        client_id=os.getenv("CLIENT_ID"),
        client_secret=os.getenv("CLIENT_SECRET")
    )
