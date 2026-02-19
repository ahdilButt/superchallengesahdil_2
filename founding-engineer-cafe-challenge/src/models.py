"""
Data models for receipt extraction.

These are intentionally minimal - extend them as you see fit.
"""

from pydantic import BaseModel
from typing import Optional


class LineItem(BaseModel):
    description: str
    quantity: Optional[float] = None
    unit: Optional[str] = None
    unit_price: Optional[float] = None
    total: float


class Receipt(BaseModel):
    receipt_id: str
    supplier: str
    date: str
    items: list[LineItem]
