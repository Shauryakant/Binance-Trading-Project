# Binance Futures Trading Bot CLI

Python CLI application for placing `MARKET` and `LIMIT` orders on Binance Futures Testnet (`USDT-M`) using the Binance Futures Testnet REST API.

Base URL used by this project:

```text
https://testnet.binancefuture.com
```

## Assignment Coverage

This project implements the required items from the assignment:

- Python 3.x application
- Binance Futures Testnet (`USDT-M`) integration
- `MARKET` and `LIMIT` orders
- `BUY` and `SELL` sides
- CLI input for `symbol`, `side`, `order type`, `quantity`, and `price` for limit orders
- Structured code with separate API/client and CLI layers
- Logging of API requests, responses, and errors to a log file
- Exception handling for invalid inputs, API errors, and network failures
- `README.md` with setup steps, run examples, and assumptions
- `requirements.txt`

## Project Structure

```text
binance_futures_trading_bot/
  bot/
    __init__.py
    client.py
    orders.py
    validators.py
    logging_config.py
  .env.example
  .gitignore
  cli.py
  README.md
  requirements.txt
```

## Features

- Place `MARKET` orders
- Place `LIMIT` orders
- Support `BUY` and `SELL`
- Validate user input before sending API requests
- Sign Binance Futures REST requests with API key and secret
- Print clear order request and response summaries in the terminal
- Write logs to `logs/trading_bot.log`

## Requirements

- Python 3.x
- Binance Futures Testnet account
- Binance Futures Testnet API key and secret
- Internet connection

## Setup

### 1. Open the project folder

Windows PowerShell:

```powershell
cd "c:\Users\HP\Desktop\coding\Python Assingment\binance_futures_trading_bot"
```

### 2. Create a virtual environment

```powershell
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```powershell
pip install -r requirements.txt
```

### 5. Create a Binance Futures Testnet account

1. Open `https://testnet.binancefuture.com`
2. Register or sign in to Binance Futures Testnet
3. Create API credentials for Futures Testnet
4. Copy the generated:
   - API key
   - Secret key

Important:

- Save the secret key immediately when Binance shows it
- Use the Futures Testnet keys, not production Binance keys
- If keys are exposed publicly, delete them and create a new pair

### 6. Configure credentials

Option A is recommended.

#### Option A: use a local `.env` file

Create `.env` from the template:

```powershell
Copy-Item .env.example .env
```

Open `.env` and replace the placeholder values:

```text
BINANCE_API_KEY=your_testnet_api_key
BINANCE_API_SECRET=your_testnet_api_secret
```

The CLI loads `.env` automatically if it exists.

#### Option B: set credentials in the shell

Windows PowerShell:

```powershell
$env:BINANCE_API_KEY="your_testnet_api_key"
$env:BINANCE_API_SECRET="your_testnet_api_secret"
```

macOS/Linux:

```bash
export BINANCE_API_KEY="your_testnet_api_key"
export BINANCE_API_SECRET="your_testnet_api_secret"
```

If both `.env` and shell environment variables are present, existing shell environment variables may be used first in the current session.

## How to Run

Run commands from inside the `binance_futures_trading_bot` directory.

### CLI arguments

```text
--symbol       Trading pair symbol, for example BTCUSDT
--side         BUY or SELL
--order-type   MARKET or LIMIT
--quantity     Order quantity
--price        Required only for LIMIT orders
```

### Example: MARKET BUY

```powershell
python cli.py --symbol BTCUSDT --side BUY --order-type MARKET --quantity 0.002
```

### Example: MARKET SELL

```powershell
python cli.py --symbol BTCUSDT --side SELL --order-type MARKET --quantity 0.002
```

### Example: LIMIT BUY

```powershell
python cli.py --symbol BTCUSDT --side BUY --order-type LIMIT --quantity 0.002 --price 70000
```

### Example: LIMIT SELL

```powershell
python cli.py --symbol BTCUSDT --side SELL --order-type LIMIT --quantity 0.002 --price 80000
```

## Sample Output

The CLI prints:

- Order request summary
- Order response details
- Success or failure message

Example success output:

```text
Order Request Summary
----------------------------------------
Symbol      : BTCUSDT
Side        : BUY
Order Type  : MARKET
Quantity    : 0.002
Price       : N/A

Order Response
----------------------------------------
Order ID    : 123456789
Status      : FILLED
Executed Qty: 0.002
Avg Price   : 74000.00

Result: Order placed successfully.
```

## Logging

Logs are written to:

```text
logs/trading_bot.log
```

The log file includes:

- API requests
- API responses
- API errors
- validation or unexpected errors

The assignment asks for logs from at least:

- one `MARKET` order
- one `LIMIT` order

One log file containing both is sufficient unless a reviewer explicitly asks for separate files.

## Error Handling

The application handles:

- invalid CLI inputs
- missing credentials
- Binance API errors
- network/request failures

Examples:

- invalid side or order type
- missing `--price` for limit orders
- invalid API key or secret
- notional too small for Binance minimum order requirements

## Assumptions

- The application is intended only for Binance Futures Testnet
- The user already has a Binance Futures Testnet account
- Exchange-specific filters such as precision and minimum notional are enforced by Binance
- For `LIMIT` orders, `timeInForce=GTC` is used by default
- `avgPrice` may be `0.00` or unavailable for a newly placed open limit order

## Notes

- This project uses direct REST calls with `requests` instead of `python-binance`
- The code is kept simple for readability, but separated into reusable modules
- `.env`, `logs/`, `.venv/`, and cache files are excluded with `.gitignore`
