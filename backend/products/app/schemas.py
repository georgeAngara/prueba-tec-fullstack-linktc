from pydantic import BaseModel, Field
from typing import Optional

class ProductIn(BaseModel):
    name: str = Field(..., max_length=120)
    description: Optional[str] = Field(None, max_length=500)
    price: float
    active: bool = True

class ProductUpdate(BaseModel):
    name: Optional[str] = Field(None, max_length=120)
    description: Optional[str] = Field(None, max_length=500)
    price: Optional[float] = None
    active: Optional[bool] = None
