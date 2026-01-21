# src/schemas.py
from typing import Optional
from pydantic import BaseModel
from src.models import Product

# Schema for creating a product (user must provide these)
class ProductCreate(BaseModel):
    name: str
    description: str  # Instructions say description is string (required for creation based on prompt logic)
    price: float
    stock: int

# Schema for updating a product (all fields optional)
class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None

# Schema for the API response (inherits from the DB model)
class ProductResponse(Product):
    pass