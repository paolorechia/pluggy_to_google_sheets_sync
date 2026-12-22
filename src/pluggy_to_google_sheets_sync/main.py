import os
import dotenv
from pluggy_to_google_sheets_sync.pluggy_client.client import PluggyClient
from pluggy_to_google_sheets_sync.spreadsheet.client import SpreadsheetClient


if __name__ == "__main__":
    dotenv.load_dotenv()

    spreadsheet_client = SpreadsheetClient()
    input_values = spreadsheet_client.get_input_values()
    print(input_values)
    pluggy_client = PluggyClient(
        client_id=os.getenv("CLIENT_ID"),
        client_secret=os.getenv("CLIENT_SECRET")
    )
