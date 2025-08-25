from pydantic import BaseModel, Field

class PurchaseIn(BaseModel):
    quantity: int = Field(..., gt=0)

class InventorySetIn(BaseModel):
    quantity: int = Field(..., ge=0)
