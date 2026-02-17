def validate_order(symbol, side, order_type, quantity):
    
    if not symbol.endswith("USDT"):
        raise ValueError("Symbol must end with USDT")

    if side not in ["BUY", "SELL"]:
        raise ValueError("Side must be BUY or SELL")

    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("Order type must be MARKET or LIMIT")

    if float(quantity) <= 0:
        raise ValueError("Quantity must be greater than 0")

    return True
