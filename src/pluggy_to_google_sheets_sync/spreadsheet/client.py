from google.oauth2 import service_account
from googleapiclient.discovery import build

from pluggy_to_google_sheets_sync.spreadsheet.model import InputRow

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
SERVICE_ACCOUNT_FILE = "service_account.json"
SPREADSHEET_ID = "15yNQGd0g0Oxc_Gl8cw-fX4ucrjRg68RGQW3rDy0BZP0"
INPUT_RANGE = "INPUT!A2:C6"

class SpreadsheetClient:
    def __init__(self):
        self.creds = service_account.Credentials.from_service_account_file(
            SERVICE_ACCOUNT_FILE, scopes=SCOPES
        )
        self.service = build(
            "sheets",
            "v4",
            credentials=self.creds
        )


    def get_input_values(self):
        result = (
            self.service.spreadsheets()
            .values()
            .get(spreadsheetId=SPREADSHEET_ID, range=INPUT_RANGE)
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
