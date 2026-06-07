import logging

def place_order(client, symbol, side, order_type, quantity, price=None):
    try:
        request = {
            "symbol": symbol,
            "side": side,
            "type": order_type,
            "quantity": quantity
        }

        if order_type == "LIMIT":
            request["price"] = price
            request["timeInForce"] = "GTC"

        logging.info(f"REQUEST => {request}")

        response = client.futures_create_order(**request)

        logging.info(f"RESPONSE => {response}")

        return response

    except Exception as e:
        logging.error(f"ERROR => {str(e)}")
        raise