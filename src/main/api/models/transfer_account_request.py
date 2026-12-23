from src.main.api.models.base_model import BaseModel
from src.main.api.generators.creation_rule import CreationRule
from typing import Annotated

class TransferAccountRequest(BaseModel):
    fromAccountId: int
    toAccountId: int
    amount: Annotated[float, CreationRule(min=500, max=10000)]

