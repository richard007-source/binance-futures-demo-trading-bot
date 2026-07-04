# Binance Futures Demo Trading Bot

## 📌 Overview

This project is a Python-based Binance Futures Demo Trading Bot built using the Binance API. It securely connects to the Binance Futures Testnet, retrieves market data, checks account information, and executes demo buy/sell orders.

---

## 🚀 Features

- Secure API authentication using .env
- Fetch Binance Futures account balance
- Get live BTCUSDT market price
- Execute Market Buy orders
- Execute Market Sell orders
- View current positions
- Log all trading activities
- Modular Python project structure

---

## 📂 Project Structure

```
trading_bot/
│
├── bot/
│   ├── client.py
│   ├── orders.py
│   ├── validators.py
│   ├── logging_config.py
│   └── __init__.py
│
├── logs/
│   └── bot.log
│
├── .env
├── requirements.txt
├── README.md
└── test_connection.py
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone <repository-url>
cd trading_bot
```

Install dependencies

```bash
pip install -r requirements.txt
```

Create a `.env` file

```env
BINANCE_API_KEY=YOUR_API_KEY
BINANCE_API_SECRET=YOUR_API_SECRET
```

---

## ▶️ Running

```bash
python test_connection.py
```

---

## 🛠️ Technologies Used

- Python
- Binance API
- python-binance
- python-dotenv
- VS Code

---

## 👨‍💻 Author

Richard