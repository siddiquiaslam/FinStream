import os
import asyncio
from infrastructure.repositories import CsvWatchlistRepository
from infrastructure.fetchers import CryptoFetcher, MockStockFetcher
from core.manager import WatchlistManager
from ui.terminal import TerminalView
from app import FinStreamApp

def main():
    # 1. Initialize Infrastructure (Persistence)
    repository = CsvWatchlistRepository("watchlist.csv")
    
    # 2. Initialize Core Logic
    manager = WatchlistManager(repository)
    
    # 3. Initialize Fetchers
    # Note: CryptoFetcher session is injected dynamically during the dashboard run loop
    fetchers = {
        'crypto': CryptoFetcher(session=None), 
        'stock': MockStockFetcher()
    }
    
    # 4. Initialize UI
    view = TerminalView()
    
    # 5. Initialize and Run App
    app = FinStreamApp(manager=manager, view=view, fetchers=fetchers)
    app.run()

if __name__ == "__main__":
    # Workaround for aiohttp on Windows
    if os.name == 'nt':
        asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
    main()
