from typing import List
from .models import Asset
from .interfaces import WatchlistRepositoryInterface

class WatchlistManager:
    def __init__(self, repository: WatchlistRepositoryInterface):
        self.repo = repository
        self.assets = self.repo.get_all()

    def add_asset(self, symbol: str, asset_type: str) -> bool:
        """Adds an asset to the watchlist. Returns True if added, False if already exists."""
        symbol = symbol.strip().upper()
        if not symbol:
            return False
            
        if any(a.symbol == symbol and a.asset_type == asset_type for a in self.assets):
            return False
            
        self.assets.append(Asset(symbol=symbol, asset_type=asset_type))
        self.repo.save_all(self.assets)
        return True

    def get_assets(self) -> List[Asset]:
        return self.assets
