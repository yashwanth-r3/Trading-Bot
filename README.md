# Binance Futures Trading Bot (Testnet)

A simple Python CLI-based trading bot that interacts with the **Binance USDT-M Futures Testnet API**.  
It supports placing MARKET and LIMIT orders with proper validation, logging, and structured output.

---

## Features

- Place MARKET orders (BUY / SELL)
- Place LIMIT orders (BUY / SELL)
- CLI-based user input
- Input validation (symbol, side, quantity, price)
- Structured API response handling
- Fetch final order status (orderId, executedQty, avgPrice)
- Logging of requests and responses
- Error handling for API and input failures

---


---

## Setup Instructions

### 1. Clone the repository

```bash
git clone <your-repo-url>
cd trading_bot


## Setup

pip install -r requirements.txt

## Environment

Create .env file:

BINANCE_API_KEY=your_key
BINANCE_API_SECRET=your_secret

## Run Market Order

python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001

## Run Limit Order

python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 30000