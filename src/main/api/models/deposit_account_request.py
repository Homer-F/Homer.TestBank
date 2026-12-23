from src.main.api.models.base_model import BaseModel
from src.main.api.generators.creation_rule import CreationRule
from typing import Annotated


class DepositAccountRequest(BaseModel):
    accountId : int
    amount : Annotated[float, CreationRule(min= 1000 , max = 9000)]