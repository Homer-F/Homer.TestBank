from src.main.api.models.base_model import BaseModel
from src.main.api.generators.creation_rule import CreationRule
from typing import Annotated

class CreditAccountRequest(BaseModel):
    accountId: int
    amount: Annotated[float, CreationRule(min=5000, max=15000)]
    termMonths: Annotated[int, CreationRule(min=1, max=12)]