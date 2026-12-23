from dataclasses import dataclass
from typing import Optional



@dataclass
class CreationRule:
    regex: Optional[str] = None
    min: Optional[float | int] = None
    max: Optional[float | int] = None

