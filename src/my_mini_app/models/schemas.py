from pydantic import BaseModel

class Item(BaseModel):
    name: str
    value: int
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    price: float
class Item(BaseModel):
    name: str
    price: float
    tax: float
class Item(BaseModel):
    name: str
    price: float
    tax: float = 0.0

# --- models/schemas.py ---
from typing import List
from pydantic import BaseModel

class Item(BaseModel):
    name: str
    price: float
    tax: float = 0.0

class Cart(BaseModel):
    items: List[Item]
