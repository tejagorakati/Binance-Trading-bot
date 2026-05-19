# Binance Futures Trading Bot

A CLI-based Python trading bot for placing orders on the Binance USDT-M Futures Testnet.

This project was built as part of a Python Developer technical assignment and demonstrates:

- Clean project architecture
- Binance Futures API integration
- CLI-based order execution
- Logging and error handling
- Input validation
- Mock testing support
- Reusable code structure

---

# Features

## Core Features

- Place MARKET orders
- Place LIMIT orders
- Support BUY and SELL sides
- Binance Futures Testnet integration
- CLI argument support
- Input validation
- Structured logging
- Exception handling

## Bonus Features

- STOP_LIMIT order support
- Mock Mode for local testing without API keys
- Clean modular architecture

---

# Tech Stack

- Python 3.x
- python-binance
- python-dotenv
- argparse
- logging

---

# Project Structure

```plaintext
trading_bot/
│
├── bot/
│   ├── __init__.py
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── utils.py
│
├── logs/
│   └── bot.log
│
├── cli.py
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation

### 1. Clone Repository
```bash
git clone <your-github-repo-url>
cd trading_bot
```

### 2. Create Virtual Environment

**Windows**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

## Environment Configuration

Create a `.env` file in the root directory.

```dotenv
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
MOCK_MODE=True
```

## Mock Mode

This project supports a mock execution mode for local development and testing.

When:
`MOCK_MODE=True`

the application simulates successful order execution without requiring active Binance Futures API credentials.

This allows:
- local CLI testing
- validation testing
- logging verification
- development without live API dependency

## Usage

**MARKET Order**
```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

**LIMIT Order**
```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 95000
```

**STOP_LIMIT Order (Bonus)**
```bash
python cli.py --symbol BTCUSDT --side SELL --type STOP --quantity 0.001 --price 95000 --stop-price 96000
```

## Example Output

**Request Summary**
```plaintext
======================================
           ORDER REQUEST
======================================
Symbol        : BTCUSDT
Side          : BUY
Type          : MARKET
Quantity      : 0.001
======================================
```

**Successful Response**
```plaintext
======================================
         ORDER SUCCESSFUL
======================================
Symbol        : BTCUSDT
Side          : BUY
Type          : MARKET
Order ID      : 123456789
Status        : FILLED
Executed Qty  : 0.001
Price         : MARKET
======================================
```

## Logging

All API requests, responses, and errors are logged to:

`logs/bot.log`

Example log:

```text
2026-05-19 19:01:05 | INFO | Running in MOCK MODE
2026-05-19 19:01:05 | INFO | Order successful | OrderID=123456789
```

## Error Handling

The application handles:

- Missing API credentials
- Invalid order types
- Invalid quantities
- Missing LIMIT order price
- Binance API exceptions
- Network failures
- Unexpected runtime exceptions

## Assumptions
- Binance Futures Testnet API keys are required for live execution
- Only USDT-M Futures symbols are supported
- Quantity and price values must be positive
- STOP_LIMIT orders are implemented as a bonus feature

## Future Improvements
- WebSocket live market streams
- Docker support
- SQLite trade history
- Retry logic for failed API requests
- Interactive CLI using Typer
- Unit and integration testing

## Requirements
- `python-binance`
- `python-dotenv`

## Author

Developed as part of a Binance Futures Trading Bot technical assignment.
