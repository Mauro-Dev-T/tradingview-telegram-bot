# 🚀 TradingView → Telegram Trading Signals Bot
<img src="assets/Gemini_Generated_Image_o0qoq8o0qoq8o0qo.png" width="600"/>

Automated system that receives TradingView webhook alerts and sends structured trading signals to Telegram in real time.

---

## 📌 Overview
<img src="assets/1000368865.jpg" width="300"/>

This is **Module 1** of a larger trading automation system. It handles the signal notification layer — the next module will include automatic order execution via exchange API (Binance/Bybit).

**Flow:**
TradingView Alert → Webhook → Python (Flask) → Telegram Bot

---

## ⚙️ Features

- Receives TradingView webhook alerts via HTTP POST
- Generates structured LONG and SHORT setups
- Calculates Entry, Stop Loss, Take Profit and R/R Ratio automatically
- Supports any TradingView strategy and any trading pair
- Includes demo mode to simulate live signals
- Lightweight and easy to deploy

---

## 🛠️ Tech Stack

- Python 3
- Flask
- Telegram Bot API
- TradingView Webhooks

---

## 📲 Signal Output Example

🚀 TRADING SIGNAL - BTCUSDT
Strategy: Bollinger Bands Reversal

📊 Market Data
- Price: 65000.0
- Time: 2026-04-06 17:21:20

🟢 LONG (BUY) Setup
- Entry: 65000.0
- Stop Loss: 64675.0
- Take Profit: 65650.0
- R/R Ratio: 1:2

🔴 SHORT (SELL) Setup
- Entry: 65000.0
- Stop Loss: 65325.0
- Take Profit: 64350.0
- R/R Ratio: 1:2

⚠️ Risk per trade: 0.5%
🤖 Automated System | TradingView + Python

---

## 🚀 Getting Started

### 1. Clone the repository
git clone https://github.com/Mauro-Dev-T/tradingview-telegram-bot.git
cd tradingview-telegram-bot

### 2. Install dependencies
pip install flask requests

### 3. Configure your credentials
Create a .env file:
TELEGRAM_BOT_TOKEN=your_bot_token
TELEGRAM_CHAT_ID=your_chat_id
WEBHOOK_SECRET=your_secret

### 4. Run the server
python app.py

### 5. Run demo mode
python demo.py

---

## 📡 TradingView Webhook Setup

In your TradingView alert, set the webhook URL to:
http://your-server-ip:5000/webhook

And use this JSON payload:
{
  "secret": "your_secret",
  "symbol": "{{ticker}}",
  "price": "{{close}}"
}

---

## 🔮 Roadmap

- [x] Module 1 — Signal notifications via Telegram
- [ ] Module 2 — Automatic order execution via Binance/Bybit API
- [ ] Module 3 — Dashboard with performance tracking

---

## 👨‍💻 Author

**Mauro Dev** — Python Developer | Trading Automation Specialist
[Upwork Profile](https://www.upwork.com/freelancers/~016463e7b3cbc8fa20)
