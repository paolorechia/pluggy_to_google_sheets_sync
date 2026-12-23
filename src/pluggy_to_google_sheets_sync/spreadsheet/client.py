from typing import TypeAlias
from google.oauth2 import service_account
from googleapiclient.discovery import build

from pluggy_to_google_sheets_sync.spreadsheet.model import InputRow

SCOPES = ["https://www.googleapis.com/auth/spreadsheets"]
SERVICE_ACCOUNT_FILE = "service_account.json"
INPUT_RANGE = "INPUT!A2:C6"
CONFIG_RANGE = "CONFIG!A2:B20"
STATE_RANGE = "SYNC_STATE!A:B"
DATA_RANGE = "DATA!A1"

AccountId: TypeAlias = str
MaxDate: TypeAlias = str


class SpreadsheetClient:
    def __init__(self, spreadsheet_id):
        self.spreadsheet_id = spreadsheet_id
        self.creds = service_account.Credentials.from_service_account_file(
            SERVICE_ACCOUNT_FILE, scopes=SCOPES
        )
        self.service = build("sheets", "v4", credentials=self.creds)

    def get_config_values(self) -> dict:
        result = (
            self.service.spreadsheets()
            .values()
            .get(spreadsheetId=self.spreadsheet_id, range=CONFIG_RANGE)
            .execute()
        )
        return {r[0]: r[1] for r in result["values"]}

    def update_sync_state(self, values: dict[AccountId, MaxDate]) -> dict:
        body = {"values": [list(row) for row in values.items()]}
        result = (
            self.service.spreadsheets()
            .values()
            .update(
                spreadsheetId=self.spreadsheet_id,
                range=STATE_RANGE,
                valueInputOption="USER_ENTERED",
                body=body,
            )
            .execute()
        )
        return result

    def get_sync_state(self) -> dict[AccountId, MaxDate] | None:
        result = (
            self.service.spreadsheets()
            .values()
            .get(spreadsheetId=self.spreadsheet_id, range=STATE_RANGE)
            .execute()
        )
        if not result.get("values"):
            return None

        return {r[0]: r[1] for r in result["values"]}

    def get_input_values(self) -> list[InputRow]:
        result = (
            self.service.spreadsheets()
            .values()
            .get(spreadsheetId=self.spreadsheet_id, range=INPUT_RANGE)
            .execute()
        )
        return [
            InputRow(item_id=r[1], account_id=r[2], bank=r[0]) for r in result["values"]
        ]

    def append_data(self, values: list[dict]) -> dict:
        if not values:
            return {}

        # 1. Fetch the header row to establish the exact column order
        header_range = f"{DATA_RANGE.split('!')[0]}!1:1"
        header_result = (
            self.service.spreadsheets()
            .values()
            .get(spreadsheetId=self.spreadsheet_id, range=header_range)
            .execute()
        )
        headers = header_result.get("values", [[]])[0]

        if not headers:
            raise ValueError(f"No header row found in {header_range}")

        # 2. Build rows strictly following the header order
        rows = [[row.get(col, "") for col in headers] for row in values]

        # 3. Append the ordered 2D list
        body = {"values": rows}
        result = (
            self.service.spreadsheets()
            .values()
            .append(
                spreadsheetId=self.spreadsheet_id,
                range=DATA_RANGE,
                valueInputOption="USER_ENTERED",
                insertDataOption="INSERT_ROWS",
                body=body,
            )
            .execute()
        )
        return result
