import csv
import os
from typing import List
from core.models import Asset

# Static Duck typing, here WatchlistRepositoryInterface is not explcitily inherited. 
# But note that when CsvWatchlistRepository is passed to WatchlistManager in mian.py, duck typing takes over 
# and python assumes that it is of type WatchlistRepositoryInterface as all signatures matches.
class CsvWatchlistRepository:
    def __init__(self, filepath: str = "watchlist.csv"):
        self.filepath = filepath

    def get_all(self) -> List[Asset]:
        if not os.path.exists(self.filepath):
            return []
            
        assets = []
        with open(self.filepath, mode='r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                assets.append(Asset(symbol=row['symbol'], asset_type=row['asset_type']))
        return assets

    def save_all(self, assets: List[Asset]) -> None:
        with open(self.filepath, mode='w', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(['symbol', 'asset_type'])
            for asset in assets:
                writer.writerow([asset.symbol, asset.asset_type])
