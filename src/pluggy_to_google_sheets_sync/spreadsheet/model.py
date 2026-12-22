from dataclasses import dataclass

@dataclass
class InputRow:
    item_id: str
    account_id: str
    bank: str
