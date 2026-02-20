# Binance Futures Trading Bot (USDT-M)

A robust Python-based CLI application for placing orders on the Binance Futures Testnet. This bot is designed with a clean, modular architecture, featuring dedicated layers for API interaction, logic execution, and input validation.

## 🚀 Features
- **Order Types:** Supports both `MARKET` and `LIMIT` orders.
- **Dual-Side Support:** Execute `BUY` (Long) and `SELL` (Short) positions.
- **Security:** Uses `python-dotenv` to manage API credentials securely.
- **Robustness:** Comprehensive error handling for network issues and API failures.
- **Logging:** Structured logging of all requests and responses saved to `trading_bot.log`.
- **Validation:** CLI inputs are validated before any API calls are made.

---

## 🛠️ Setup Instructions

### 1. Prerequisites
- Python 3.8 or higher
- A Binance Futures Testnet account and API credentials

### 2. Installation
Clone the repository (or extract the zip) and navigate to the project root:
```bash
# Create a virtual environment
python -m venv venv

# Activate the environment (Windows)
.\venv\Scripts\activate

# Activate the environment (Mac/Linux)
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Trading Bot

## Configuration

Create a `.env` file in the root directory and add your Testnet credentials:

```plaintext
BINANCE_API_KEY=your_api_key_here
BINANCE_API_SECRET=your_secret_key_here
```

---

## 💻 Usage Examples

**Place a Market Buy Order**

```bash
python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.005
```

**Place a Limit Sell Order**

```bash
python cli.py --symbol BTCUSDT --side SELL --type LIMIT --quantity 0.005 --price 100000
```

---

## 📂 Project Structure

- `bot/client.py`: Initializes the Binance client targeting the Testnet.
- `bot/orders.py`: Contains the logic for order placement and response handling.
- `bot/validators.py`: Ensures CLI arguments (price, qty, symbol) are valid.
- `bot/logging_config.py`: Centralized logging setup.
- `cli.py`: The entry point for the application.

---

## 📝 Assumptions

- The user has sufficient margin balance in their Binance Futures Testnet account.
- The symbol provided follows the Binance naming convention (e.g., `BTCUSDT`).
- The quantity follows the minimum "lot size" requirements of the specific trading pair.

---

## ✅ Final Check Before Zipping

1. **Run the Market Order:**
   ```bash
   python cli.py --symbol BTCUSDT --side BUY --type MARKET --quantity 0.001
   ```
2. **Verify Logs:** Open `trading_bot.log`. It should now contain both your **LIMIT** success and your **MARKET** success.
3. **Clean up:** Delete the `__pycache__` folder if it's there (it's just junk).

---

