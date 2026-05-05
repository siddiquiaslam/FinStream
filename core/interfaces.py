from abc import ABC, abstractmethod
from typing import List, Protocol
from .models import Asset, PriceData

class BaseFetcher(ABC):
    @abstractmethod
    async def fetch_price(self, asset: Asset) -> PriceData:
        pass

class WatchlistRepositoryInterface(Protocol):
    def get_all(self) -> List[Asset]:
        ...
        
    def save_all(self, assets: List[Asset]) -> None:
        ...
