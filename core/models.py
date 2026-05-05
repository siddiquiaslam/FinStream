from dataclasses import dataclass
from typing import Optional

@dataclass
class Asset:
    symbol: str
    asset_type: str  # 'crypto' or 'stock'

@dataclass
class PriceData:
    symbol: str
    price: float
    timestamp: str
    error: Optional[str] = None
