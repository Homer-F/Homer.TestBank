from src.main.api.models.base_model import BaseModel


class TransactionResponse(BaseModel):
        transactionId: int
        type: str
        amount: float
        fromAccountId: int | None = None
        toAccountId: int | None = None
        createdAt: str

class TransactionAccountResponse(BaseModel):
        id: int
        number: str
        balance: float
        transactions: list[TransactionResponse] = []

