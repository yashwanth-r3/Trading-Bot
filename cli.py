import argparse
from bot.client import get_client
from bot.orders import place_order
from bot.validators import *
from bot.logging_config import setup_logger

setup_logger()

def main():
    parser = argparse.ArgumentParser(description="Binance Futures Trading Bot")

    parser.add_argument("--symbol", required=True, help="e.g. BTCUSDT")
    parser.add_argument("--side", required=True, help="BUY or SELL")
    parser.add_argument("--type", required=True, help="MARKET or LIMIT")
    parser.add_argument("--quantity", type=float, required=True, help="Order quantity")
    parser.add_argument("--price", type=float, help="Required for LIMIT orders")

    args = parser.parse_args()

    try:
        # validations
        validate_side(args.side)
        validate_type(args.type)
        validate_quantity(args.quantity)
        validate_limit_price(args.type, args.price)

        # client
        client = get_client()

        # place order
        result = place_order(
            client,
            args.symbol,
            args.side,
            args.type,
            args.quantity,
            args.price
        )

        print("\n================ ORDER RESPONSE ================")
        print(result)

        # safe extraction
        order_id = result.get("orderId")

        print("\n================ SUMMARY ================")
        print("Order ID:", order_id)
        print("Status:", result.get("status"))
        print("Executed Qty:", result.get("executedQty", "0"))

        # fetch final status from Binance
        if order_id:
            try:
                order_status = client.futures_get_order(
                    symbol=args.symbol,
                    orderId=order_id
                )

                print("\n================ FINAL ORDER STATUS ================")
                print("Status:", order_status.get("status"))
                print("Executed Qty:", order_status.get("executedQty"))
                print("Avg Price:", order_status.get("avgPrice"))

            except Exception as e:
                print("Could not fetch final order status:", str(e))
        else:
            print("\nWarning: No orderId returned, skipping status check.")

    except Exception as e:
        print("\nFAILED:", str(e))


if __name__ == "__main__":
    main()