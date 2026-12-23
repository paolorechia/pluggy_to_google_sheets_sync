from dataclasses import dataclass


@dataclass
class EnvConfig:
    CLIENT_ID: str
    CLIENT_SECRET: str
    SPREADSHEET_ID: str
