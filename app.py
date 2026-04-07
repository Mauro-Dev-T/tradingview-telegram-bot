from flask import Flask, request, jsonify
import requests
from datetime import datetime

# ⚠️ ESTO TIENE QUE ESTAR ARRIBA
app = Flask(__name__)

# 🔐 CONFIG
TELEGRAM_TOKEN = "8458245974:AAGxcZLZ6z6QIrciUkwipd_hK5P_kgrRtB0"
CHAT_ID = "6216459013"
SECRET = "mysecret"


# 📲 ENVIAR MENSAJE A TELEGRAM
def send_telegram_message(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage"

    payload = {
        "chat_id": CHAT_ID,
        "text": message,
        "parse_mode": "Markdown"
    }

    try:
        response = requests.post(url, json=payload, timeout=5)
        print("Telegram response:", response.status_code, response.text)
    except Exception as e:
        print("Telegram error:", e)


# 🧠 GENERAR SEÑAL PRO
def process_signal(data):
    symbol = data.get("symbol", "UNKNOWN")
    price = float(data.get("price", 0))

    risk_percent = 0.005

    sl_long = round(price * (1 - risk_percent), 5)
    tp_long = round(price * (1 + (risk_percent * 2)), 5)

    sl_short = round(price * (1 + risk_percent), 5)
    tp_short = round(price * (1 - (risk_percent * 2)), 5)

    time_now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    message = f"""
🚀 *TRADING SIGNAL - {symbol}*
*Strategy:* Bollinger Bands Reversal  

━━━━━━━━━━━━━━━━━━

📊 *Market Data*  
• Price: {price}  
• Time: {time_now}  

━━━━━━━━━━━━━━━━━━

🟢 *LONG (BUY) Setup*  
• Entry: {price}  
• Stop Loss: {sl_long}  
• Take Profit: {tp_long}  
• R/R Ratio: 1:2  

━━━━━━━━━━━━━━━━━━

🔴 *SHORT (SELL) Setup*  
• Entry: {price}  
• Stop Loss: {sl_short}  
• Take Profit: {tp_short}  
• R/R Ratio: 1:2  

━━━━━━━━━━━━━━━━━━

⚠️ Risk per trade: 0.5%  
🤖 Automated System | TradingView + Python
"""
    return message


# 🌐 WEBHOOK
@app.route("/webhook", methods=["POST"])
def webhook():
    data = request.json

    print(f"[{datetime.now()}] Incoming data: {data}")

    if not data or data.get("secret") != SECRET:
        return jsonify({"error": "Unauthorized"}), 403

    message = process_signal(data)
    send_telegram_message(message)

    print(f"[{datetime.now()}] Signal sent to Telegram")

    return jsonify({"status": "signal sent"}), 200


# ▶️ RUN
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
