import logging
from binance.exceptions import BinanceAPIException

logger = logging.getLogger("OrderManager")

def place_futures_order(client, symbol, side, order_type, quantity, price=None):
    try:
        params = {
            "symbol": symbol.upper(),
            "side": side.upper(),
            "type": order_type.upper(),
            "quantity": quantity,
        }

        if order_type.upper() == "LIMIT":
            params["price"] = str(price)
            params["timeInForce"] = "GTC"  # Good 'Til Cancelled

        logger.info(f"Placing Order: {params}")
        
        # This targets the USDT-M Futures API
        response = client.futures_create_order(**params)
        
        logger.info(f"Order Response: {response}")
        return response

    except BinanceAPIException as e:
        logger.error(f"Binance API Error: {e.message}")
        return {"error": e.message}
    except Exception as e:
        logger.error(f"Unexpected Error: {str(e)}")
        return {"error": str(e)}