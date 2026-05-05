import os
import msvcrt
from typing import List
from core.models import Asset, PriceData

class TerminalView:
    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def show_menu(self) -> str:
        self.clear_screen()
        print("=== FinStream Terminal ===")
        print("1) Add Stock to Watchlist")
        print("2) Add Crypto to Watchlist")
        print("3) Show Current Watchlist")
        print("4) Launch Live Dashboard")
        print("5) Exit")
        print("="*26)
        return input("Select an option: ").strip()

    def get_input(self, prompt: str) -> str:
        return input(prompt).strip()

    def show_message(self, message: str, wait_for_enter: bool = True):
        print(message)
        if wait_for_enter:
            input("Press Enter to continue...")

    def display_watchlist(self, assets: List[Asset]):
        self.clear_screen()
        print("=== Current Watchlist ===")
        if not assets:
            print("Watchlist is empty.")
        else:
            for a in assets:
                print(f"- {a.symbol} ({a.asset_type})")
        print("=========================")
        input("Press Enter to continue...")

    def display_dashboard_frame(self, assets: List[Asset], results: List[PriceData]):
        self.clear_screen()
        print("=== LIVE DASHBOARD (Press 'M' to return to Menu) ===")
        print(f"{'Asset':<10} | {'Type':<8} | {'Price':<12} | {'Time'}")
        print("-" * 50)
        
        for asset, result in zip(assets, results):
            if result.error:
                price_str = f"ERR: {result.error}"
            else:
                price_str = f"${result.price:,.2f}"
            
            print(f"{asset.symbol:<10} | {asset.asset_type.capitalize():<8} | {price_str:<12} | {result.timestamp}")
        
        print("-" * 50)
        print("Fetching next update in 2 seconds...")

    def check_exit_keypress(self) -> bool:
        """Returns True if user pressed 'm' or 'q'"""
        if msvcrt.kbhit():
            key = msvcrt.getch().decode('utf-8').lower()
            if key in ['m', 'q']:
                return True
        return False
