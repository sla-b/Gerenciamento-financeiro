from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class BudgetsBase(BaseModel):
    nome: str = Field(min_length=1, max_length=50)
    limite: Decimal = Field(max_digits=12, decimal_places=2)


class BudgetsCreate(BudgetsBase):
    category_id: int


class Budget(BudgetsBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    category_id: int
        