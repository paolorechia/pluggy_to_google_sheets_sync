from pydantic import BaseModel


class PluggyTransaction(BaseModel):
    id: str
    accountId: str
    description: str
    currencyCode: str
    amount: float
    date: str
    status: str
    type: str
    operationType: str
    category: str | None
