import requests
import time

URL = "http://localhost:5000/webhook"

signals = [
    {"symbol": "BTCUSDT", "price": "65000"},
    {"symbol": "ETHUSDT", "price": "3200"},
    {"symbol": "DOGEUSD", "price": "0.15"},
]

for signal in signals:
    data = {
        "secret": "mysecret",
        "symbol": signal["symbol"],
        "price": signal["price"]
    }

    response = requests.post(URL, json=data)
    print(f"Sent {signal['symbol']} → Status: {response.status_code}")

    time.sleep(3)  # pausa para que parezca real

print("Demo finished 🚀")
