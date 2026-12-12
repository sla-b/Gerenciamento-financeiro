from pydantic import BaseModel, ConfigDict, Field


class CategoriesBase(BaseModel):
    nome: str = Field(min_length=1, max_length=70)
    tipo: str


class CategoriesCreate(CategoriesBase):
    pass


class Category(CategoriesBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
        