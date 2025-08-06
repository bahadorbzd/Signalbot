# SignalBot

SignalBot is a cryptocurrency price prediction dashboard using KuCoin market data.

## 🛠️ How to Use

### 1. Add a New Market

To add a new KuCoin market (e.g., `ETH`), follow these steps:

- Open the file: `signalbot/settings.py`
- Locate the `KUCOIN_MARKETS` list:
  ```python
  KUCOIN_MARKETS = [
      'BTC-USDT',
  ]
  ```
- Add your desired market to this list:
  ```python
  KUCOIN_MARKETS = [
      'BTC-USDT',
      'ETH-USDT',
  ]
  ```

💡 You can find available market symbols here:  
[https://api.kucoin.com/api/v2/symbols](https://api.kucoin.com/api/v2/symbols)

---

### 2. Build and Start the Project

From the root directory of the project, run:

```bash
docker compose up --build -d
```

Wait until the project is fully up and running.

---

### 3. Access the Dashboard

Once the service is running, open the following URL in your browser:

👉 [http://127.0.0.1:8501](http://127.0.0.1:8501)

There you'll find the price prediction dashboard for the configured KuCoin markets.

---

## ✅ Notes

- Make sure Docker is installed on your system.
- The dashboard may take a moment to fully load after startup.