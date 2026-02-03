python bot\orders.py


from bot.client import get_client
from bot.logging_config import get_logger

logger = get_logger()

def place_market_order(symbol: str, side: str, quantity: float):
    try:
        client = get_client()
        logger.info(f"Placing MARKET order: {symbol} {side} {quantity}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="MARKET",
            quantity=quantity
        )

        logger.info(f"Market order response: {order}")
        return order

    except Exception as e:
        logger.error(f"Market order failed: {e}")
        raise


def place_limit_order(symbol: str, side: str, quantity: float, price: float):
    try:
        client = get_client()
        logger.info(f"Placing LIMIT order: {symbol} {side} {quantity} @ {price}")

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type="LIMIT",
            quantity=quantity,
            timeInForce="GTC",
            price=price
        )

        logger.info(f"Limit order response: {order}")
        return order

    except Exception as e:
        logger.error(f"Limit order failed: {e}")
        raise
