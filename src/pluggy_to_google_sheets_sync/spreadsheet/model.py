from pydantic import BaseModel


class InputRow(BaseModel):
    item_id: str
    account_id: str
    bank: str
