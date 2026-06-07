def validate_side(side):
    if side not in ["BUY", "SELL"]:
        raise ValueError("side must be BUY or SELL")

def validate_type(order_type):
    if order_type not in ["MARKET", "LIMIT"]:
        raise ValueError("type must be MARKET or LIMIT")

def validate_quantity(qty):
    if qty <= 0:
        raise ValueError("quantity must be > 0")

def validate_limit_price(order_type, price):
    if order_type == "LIMIT" and not price:
        raise ValueError("price required for LIMIT order")