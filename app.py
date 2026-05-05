import asyncio
import aiohttp
from typing import Dict
from core.manager import WatchlistManager
from core.interfaces import BaseFetcher
from core.models import PriceData
from ui.terminal import TerminalView

class FinStreamApp:
    def __init__(self, manager: WatchlistManager, view: TerminalView, fetchers: Dict[str, BaseFetcher]):
        self.manager = manager
        self.view = view
        self.fetchers = fetchers

    def run(self):
        # avoids if else / match case ladder using Dictionary Dispatcher
        actions = {
            '1': self.handle_add_stock,
            '2': self.handle_add_crypto,
            '3': self.handle_show_watchlist,
            '4': self.handle_dashboard,
            '5': self.handle_exit
        }
        
        running = True
        while running:
            choice = self.view.show_menu()
            handler = actions.get(choice, self.handle_invalid)
            running = handler()

    def handle_add_stock(self) -> bool:
        symbol = self.view.get_input("Enter stock symbol (e.g. AAPL): ").upper()
        if self.manager.add_asset(symbol, 'stock'):
            self.view.show_message(f"Added {symbol} to watchlist!")
        else:
            self.view.show_message(f"{symbol} is invalid or already in the watchlist!")
        return True

    def handle_add_crypto(self) -> bool:
        symbol = self.view.get_input("Enter crypto symbol (e.g. BTC): ").upper()
        if self.manager.add_asset(symbol, 'crypto'):
            self.view.show_message(f"Added {symbol} to watchlist!")
        else:
            self.view.show_message(f"{symbol} is invalid or already in the watchlist!")
        return True

    def handle_show_watchlist(self) -> bool:
        self.view.display_watchlist(self.manager.get_assets())
        return True

    def handle_dashboard(self) -> bool:
        try:
            asyncio.run(self.run_dashboard_loop())
        except Exception as e:
            self.view.show_message(f"Dashboard crashed: {e}")
        return True

    def handle_exit(self) -> bool:
        self.view.show_message("Exiting FinStream. Goodbye!", wait_for_enter=False)
        return False

    def handle_invalid(self) -> bool:
        self.view.show_message("Invalid option.")
        return True

    async def run_dashboard_loop(self):
        # Create session here so it stays alive during the dashboard loop
        async with aiohttp.ClientSession() as session:
            # Inject session into CryptoFetcher
            if 'crypto' in self.fetchers and hasattr(self.fetchers['crypto'], 'session'):
                self.fetchers['crypto'].session = session

            while True:
                if self.view.check_exit_keypress():
                    break
                
                assets = self.manager.get_assets()
                if not assets:
                    self.view.show_message("Watchlist is empty. Press Enter to return to menu.")
                    break

                tasks = []
                for asset in assets:
                    fetcher = self.fetchers.get(asset.asset_type)
                    if fetcher:
                        tasks.append(fetcher.fetch_price(asset))
                    else:
                        async def error_result(sym):
                            return PriceData(symbol=sym, price=0.0, timestamp="", error="No fetcher")
                        tasks.append(error_result(asset.symbol))

                results = await asyncio.gather(*tasks)
                
                self.view.display_dashboard_frame(assets, results)
                
                # Wait loop, checking for exit
                for _ in range(20):
                    if self.view.check_exit_keypress():
                        return # Exit the entire dashboard loop
                    await asyncio.sleep(0.1)
