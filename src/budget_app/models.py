from dataclasses import dataclass, asdict
from datetime import datetime
from typing import Literal

CategoryType = Literal["income", "expense"]

@dataclass
class Category:
    id: int
    name: str
    type: CategoryType

    def to_dict(self):
        return asdict(self)

@dataclass
class Transaction:
    id: int
    amount: float
    category_id: int
    comment: str
    created_at: str

    def to_dict(self):
        return asdict(self)

    @staticmethod
    def now_iso() -> str:
        return datetime.now().replace(microsecond=0).isoformat()
