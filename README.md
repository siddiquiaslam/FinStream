# FinStream Terminal

FinStream Terminal is a lightweight, console-based application designed to help users manage a watchlist of financial assets (stocks and cryptocurrencies) and view their live prices in a dashboard. It leverages asynchronous programming and modern Object-Oriented design principles to fetch real-time (or mocked) price data efficiently.

## Features

- **Watchlist Management**: Add and remove stocks and cryptocurrencies to a persistent watchlist.
- **Persistent Storage**: Watchlist data is safely managed via the Repository pattern and saved to a CSV file.
- **Live Dashboard**: View real-time price updates for all assets in your watchlist.
- **Asynchronous Data Fetching**: Utilizes `asyncio` and `aiohttp` for concurrent and non-blocking fetching of price data from a public API.
- **Interactive Menu**: A simple command-line interface for easy navigation, powered by a dictionary dispatch routing system.
- **Dashboard Control**: Ability to gracefully exit the live dashboard by pressing 'M' or 'Q' without blocking the async event loop.

## How to Run

1.  **Prerequisites**: Ensure you have Python 3.10+ installed.
2.  **Environment Setup**: We recommend using `uv` for modern dependency management.
3.  **Install Dependencies**:
    ```bash
    uv pip install aiohttp
    ```
4.  **Run the Application**:
    ```bash
    uv run python main.py
    ```

## 🧠 Tech Bites (What Makes This Code Great)

This project isn't just a simple script—it's engineered using professional software architecture patterns. Here are the technical highlights:

*   **Dictionary Dispatch Pattern**: We completely eliminated long, unreadable `if-elif-else` ladders in our menu system. Menu routing is handled via a clean, scalable `O(1)` dictionary mapping functions to keys.
*   **Structural Subtyping (Protocols)**: Instead of rigid inheritance, the `WatchlistRepositoryInterface` uses Python's `typing.Protocol`. This enables true "Static Duck Typing", completely decoupling our business logic from our infrastructure storage mechanism.
*   **Dependency Injection**: The `main.py` file acts purely as an IoC (Inversion of Control) container. It wires together the database repository, fetchers, and UI, and explicitly injects them into the `FinStreamApp`. 
*   **The Strategy Pattern**: Both `CryptoFetcher` and `MockStockFetcher` implement a common `BaseFetcher` abstract class. The application loop doesn't care *what* it is fetching, it just iterates blindly and calls `fetcher.fetch_price()`.
*   **True Concurrency**: We use `asyncio.gather(*tasks)` to fire off all HTTP requests simultaneously, making the dashboard updates blazing fast regardless of how many assets are in the watchlist.

## Architecture Breakdown

The codebase is strictly separated into logical layers (Domain, Infrastructure, and Presentation) following SOLID principles.

### `core/` (Domain Layer)
Contains the business logic and fundamental rules of the application. It has zero dependencies on external services or UI.
-   **`models.py`**: Defines strict data structures using `@dataclass` (`Asset`, `PriceData`).
-   **`interfaces.py`**: Enforces contracts using `ABC` (`BaseFetcher`) and `Protocol` (`WatchlistRepositoryInterface`).
-   **`manager.py`**: Houses the `WatchlistManager`, strictly handling business rules like validating assets and checking for duplicates.

### `infrastructure/` (Data & External Services)
Handles all communication with the outside world (Files, APIs).
-   **`repositories.py`**: Contains `CsvWatchlistRepository`. This decouples file I/O from the app. You could swap this for a `SqlWatchlistRepository` without changing a single line of business logic!
-   **`fetchers.py`**: Contains concrete implementations for fetching data: `CryptoFetcher` (via Binance API) and `MockStockFetcher`.

### `ui/` (Presentation Layer)
-   **`terminal.py`**: The `TerminalView` class is responsible solely for rendering text to the console, clearing the screen, and capturing user input.

### Application Root
-   **`app.py`**: The `FinStreamApp` controller. It orchestrates the flow between the UI, the Manager, and the Fetchers, and runs the asynchronous dashboard loop.
-   **`main.py`**: The entry point. It contains zero logic—it only handles Dependency Injection and boots the app.
