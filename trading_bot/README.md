# Binance Futures Testnet Trading Bot

## Overview

This project is a simplified Python trading bot for Binance Futures Testnet (USDT-M).

## Features

- MARKET orders
- LIMIT orders
- BUY and SELL support
- CLI validation
- Logging
- Error handling

## Setup

### Install dependencies

```bash
pip install -r requirements.txt
```

### Configure environment variables

Rename `.env.example` to `.env`

```env
BINANCE_API_KEY=your_api_key
BINANCE_API_SECRET=your_api_secret
```

## Run Examples

### MARKET BUY

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
```

### LIMIT SELL

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.001 --price 70000
```

## Logs

Logs are stored in:

```text
logs/trading_bot.log
```
