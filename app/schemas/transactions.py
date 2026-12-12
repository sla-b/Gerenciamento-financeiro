from datetime import date
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field


class TransacoesBase(BaseModel):
    valor: Decimal = Field(max_digits=12, decimal_places=2)


class TransacoesCreate(TransacoesBase):
    category_id: int
    descricao: str | None = Field(default=None, max_length=70)
    data: date = Field(default_factory=date.today)


class Transacoes(TransacoesBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    category_id: int
    descricao: str | None
    data: date