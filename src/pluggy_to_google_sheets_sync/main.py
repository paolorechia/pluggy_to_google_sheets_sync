import os
import dotenv
from pluggy_to_google_sheets_sync.pluggy_client.client import PluggyClient
from pluggy_to_google_sheets_sync.spreadsheet.client import SpreadsheetClient
from pluggy_to_google_sheets_sync.env_config import EnvConfig

from datetime import datetime, timedelta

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

    sync_state = spreadsheet_client.get_sync_state()
    print("Sync state: ", sync_state)

    # Initialize state if does not yet exist
    if not sync_state:
        print("Sync state not found, initializing")
        start_date = datetime.strptime(config["START_DATE"], "%Y-%m-%d") - timedelta(
            days=1
        )
        values = {}
        for input_value in input_values:
            values[input_value.account_id] = start_date.strftime("%Y-%m-%d")

        spreadsheet_client.update_sync_state(values)
        sync_state = spreadsheet_client.get_sync_state()
        print("Initialized sync state: ", sync_state)

    pluggy_client = PluggyClient(
        client_id=env_config.CLIENT_ID, client_secret=env_config.CLIENT_SECRET
    )

    today = datetime.today()
    print("Today: ", today)
    for account_id, last_retrieved_date in sync_state.items():
        print(f"Retrieving data for account {account_id}")
        first_date_to_fetch = datetime.strptime(
            last_retrieved_date, "%Y-%m-%d"
        ) + timedelta(days=1)

        last_date_to_fetch = today
        date_to_fetch = first_date_to_fetch

        while date_to_fetch < last_date_to_fetch:
            print(f"Retrieving date {date_to_fetch}")

            date_to_fetch_str = date_to_fetch.strftime("%Y-%m-%d")
            date_to_fetch_plus_1_str = (date_to_fetch + timedelta(days=1)).strftime(
                "%Y-%m-%d"
            )
            # Transactional block, things could go wrong in here...
            # but that's the limitation we have since spreadsheets don't support transactions like a database
            # And we're not spending money on a database for this project :)
            transactions = pluggy_client.list_transactions(
                account_id,
                date_to_fetch_str,
                date_to_fetch_plus_1_str,
            )
            print("Retrieved transactions", transactions)
            json_data = [t.model_dump() for t in transactions]
            print("Json data:", json_data)
            spreadsheet_client.append_data(json_data)

            # Update sync state to avoid duplicates
            sync_state[account_id] = date_to_fetch_str
            spreadsheet_client.update_sync_state(sync_state)
            # End of transactional block, things are safe again

            # Increment date by 1
            date_to_fetch = date_to_fetch + timedelta(days=1)
