from pydantic import BaseModel, Field, field_validator
from typing import Optional

class BookSchema(BaseModel):
    id: Optional[int] = None
    titulo: str = Field(..., min_length=1)
    autor: str = Field(..., min_length=1)
    preco: float = Field(..., gt=0)  # Preço maior que zero
    isbn: str = Field(..., min_length=10)

    @field_validator('isbn')
    @classmethod
    def validar_isbn_formato(cls, v):
        if "-" not in v:
            raise ValueError('O ISBN deve conter hifens para ser considerado válido')
        return v