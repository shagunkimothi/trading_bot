def validate_inputs(symbol, side, order_type, quantity, price):
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT (e.g., BTCUSDT)")
    
    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")
    
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Type must be MARKET or LIMIT")
        
    if quantity <= 0:
        raise ValueError("Quantity must be a positive number")
        
    if order_type == "LIMIT" and (price is None or price <= 0):
        raise ValueError("Price is required and must be positive for LIMIT orders")
    
    return True