import argparse

from bot.client import BinanceFuturesClient
from bot.logging_config import logger
from bot.orders import OrderManager
from bot.validators import (
    validate_order_type,
    validate_price,
    validate_quantity,
    validate_side,
    validate_symbol,
)


def display_summary(symbol, side, order_type, quantity, price=None):
    print("\n========== ORDER REQUEST SUMMARY ==========")
    print(f"Symbol      : {symbol}")
    print(f"Side        : {side}")
    print(f"Order Type  : {order_type}")
    print(f"Quantity    : {quantity}")

    if price:
        print(f"Price       : {price}")


def display_response(response):
    print("\n========== ORDER RESPONSE ==========")
    print(f"Order ID       : {response.get('orderId')}")
    print(f"Status         : {response.get('status')}")
    print(f"Executed Qty   : {response.get('executedQty')}")
    print(f"Average Price  : {response.get('avgPrice')}")
    print("\nOrder placed successfully!")


def main():
    parser = argparse.ArgumentParser(
        description="Binance Futures Testnet Trading Bot"
    )

    parser.add_argument("--symbol", required=True)
    parser.add_argument("--side", required=True)
    parser.add_argument("--type", required=True)
    parser.add_argument("--quantity", required=True, type=float)
    parser.add_argument("--price", type=float)

    args = parser.parse_args()

    try:
        symbol = validate_symbol(args.symbol)
        side = validate_side(args.side)
        order_type = validate_order_type(args.type)
        quantity = validate_quantity(args.quantity)
        price = validate_price(args.price)

        if order_type == "LIMIT" and price is None:
            raise ValueError("LIMIT order requires --price")

        display_summary(symbol, side, order_type, quantity, price)

        client = BinanceFuturesClient().get_client()

        order_manager = OrderManager(client)

        response = order_manager.place_order(
            symbol=symbol,
            side=side,
            order_type=order_type,
            quantity=quantity,
            price=price,
        )

        display_response(response)

    except Exception as e:
        logger.error(str(e))
        print(f"\nError: {e}")


if __name__ == "__main__":
    main()
