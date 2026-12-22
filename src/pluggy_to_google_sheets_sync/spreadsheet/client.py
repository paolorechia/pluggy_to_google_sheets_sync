from google.oauth2 import service_account
from googleapiclient.discovery import build

from pluggy_to_google_sheets_sync.spreadsheet.model import InputRow

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
SERVICE_ACCOUNT_FILE = "service_account.json"
INPUT_RANGE = "INPUT!A2:C6"
CONFIG_RANGE = "CONFIG!A2:B20"
STATE_RANGE = "SYNC_STATE"

class SpreadsheetClient:
    def __init__(self, spreadsheet_id):
        self.spreadsheet_id = spreadsheet_id
        self.creds = service_account.Credentials.from_service_account_file(
            SERVICE_ACCOUNT_FILE, scopes=SCOPES
        )
        self.service = build(
            "sheets",
            "v4",
            credentials=self.creds
        )

    def get_config_values(self) -> dict:
        result = (
            self.service.spreadsheets()
            .values()
            .get(spreadsheetId=self.spreadsheet_id, range=CONFIG_RANGE)
            .execute()
        )
        return {
            r[0]: r[1] for r in result['values']
        }
      

    def get_input_values(self) -> list[InputRow]:
        result = (
            self.service.spreadsheets()
            .values()
            .get(spreadsheetId=self.spreadsheet_id, range=INPUT_RANGE)
            .execute()
        )
        return [
            InputRow(
                r[1],
                r[2],
                r[0]
            )
            for r in result['values']
        ]
