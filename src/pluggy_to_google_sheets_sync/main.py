import os
import dotenv
from pluggy_to_google_sheets_sync.pluggy_client.client import PluggyClient
from pluggy_to_google_sheets_sync.spreadsheet.client import SpreadsheetClient
from pluggy_to_google_sheets_sync.env_config import EnvConfig

if __name__ == "__main__":
    dotenv.load_dotenv()
    env_config = EnvConfig(
        CLIENT_ID=os.getenv("CLIENT_ID"),
        CLIENT_SECRET=os.getenv("CLIENT_SECRET"),
        SPREADSHEET_ID=os.getenv("SPREADSHEET_ID"),
    )

    spreadsheet_client = SpreadsheetClient(
        spreadsheet_id=env_config.SPREADSHEET_ID,
    )

    config = spreadsheet_client.get_config_values()
    print("Config:", config)
    input_values = spreadsheet_client.get_input_values()
    print("Input values:", input_values)

    pluggy_client = PluggyClient(
        client_id=env_config.CLIENT_ID,
        client_secret=env_config.CLIENT_SECRET
    )
