import argparse
import sys
from bot.logging_config import setup_logging
from bot.client import get_futures_client
from bot.orders import place_futures_order

from bot.validators import validate_inputs
def main():
    setup_logging()
    
    parser = argparse.ArgumentParser(description="Binance Futures Testnet Trading Bot")
    parser.add_argument("--symbol", type=str, required=True, help="Trading pair (e.g. BTCUSDT)")
    parser.add_argument("--side", type=str, required=True, choices=["BUY", "SELL"])
    parser.add_argument("--type", type=str, required=True, choices=["MARKET", "LIMIT"])
    parser.add_argument("--quantity", type=float, required=True)
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    try:
        # 1. Validate
        validate_inputs(args.symbol, args.side, args.type, args.quantity, args.price)
        
        # 2. Get Client
        client = get_futures_client()
        
        # 3. Summary
        print("\n--- Order Request Summary ---")
        print(f"Pair: {args.symbol.upper()} | Side: {args.side} | Type: {args.type} | Qty: {args.quantity}")
        if args.price: print(f"Price: {args.price}")
        print("-----------------------------\n")

        # 4. Place Order
        res = place_futures_order(client, args.symbol, args.side, args.type, args.quantity, args.price)

        # 5. Output Results
        if "error" in res:
            print(f"❌ FAILED: {res['error']}")
        else:
            print("✅ SUCCESS!")
            print(f"Order ID: {res.get('orderId')}")
            print(f"Status:   {res.get('status')}")
            print(f"Avg Price: {res.get('avgPrice', 'N/A')}")
            print(f"Exec Qty: {res.get('executedQty')}")

    except Exception as e:
        print(f"❌ Error: {str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()