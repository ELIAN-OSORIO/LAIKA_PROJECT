from dataclasses import dataclass
from datetime import datetime
from typing import Optional, List


@dataclass
class Price:
    amount: float
    currency: str


@dataclass
class Stock:
    quantity: int
    warehouse_location: str


@dataclass
class Category:
    id: str
    name: str


@dataclass
class Product:
    id: str
    sku: str
    name: str
    description: str
    price: Price
    category: Category
    stock: Stock
    status: str
    is_featured: bool
    tags: List[str]
    created_at: datetime
    updated_at: datetime
    deleted_at: Optional[datetime]
    created_by: str
    updated_by: str
