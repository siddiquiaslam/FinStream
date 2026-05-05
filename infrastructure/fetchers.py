import aiohttp
import asyncio
import random
from datetime import datetime
from core.models import Asset, PriceData
from core.interfaces import BaseFetcher

class CryptoFetcher(BaseFetcher):
    """Fetches real live crypto prices from Binance Public API."""
    
    BASE_URL = "https://api.binance.com/api/v3/ticker/price?symbol="
    
    def __init__(self, session: aiohttp.ClientSession):
        self.session = session
    
    async def fetch_price(self, asset: Asset) -> PriceData:
        symbol = asset.symbol.upper()
        if not symbol.endswith("USDT"):
            symbol += "USDT"
            
        url = f"{self.BASE_URL}{symbol}"
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        try:
            async with self.session.get(url) as response:
                if response.status == 200:
                    data = await response.json()
                    price = float(data.get("price", 0.0))
                    return PriceData(symbol=asset.symbol.upper(), price=price, timestamp=timestamp)
                else:
                    return PriceData(symbol=asset.symbol.upper(), price=0.0, timestamp=timestamp, error=f"API Error {response.status}")
        except Exception as e:
            return PriceData(symbol=asset.symbol.upper(), price=0.0, timestamp=timestamp, error=str(e))

class MockStockFetcher(BaseFetcher):
    """Mocks stock prices for now. Generates realistic random fluctuations."""
    
    def __init__(self):
        self.base_prices = {
            "AAPL": 175.50,
            "MSFT": 415.20,
            "TSLA": 180.10,
            "GOOG": 140.00
        }
    
    async def fetch_price(self, asset: Asset) -> PriceData:
        await asyncio.sleep(random.uniform(0.1, 0.5))
        
        symbol = asset.symbol.upper()
        timestamp = datetime.now().strftime("%H:%M:%S")
        
        base_price = self.base_prices.get(symbol, 100.0)
        fluctuation = base_price * random.uniform(-0.005, 0.005)
        new_price = base_price + fluctuation
        
        self.base_prices[symbol] = new_price
        
        return PriceData(symbol=symbol, price=new_price, timestamp=timestamp)
