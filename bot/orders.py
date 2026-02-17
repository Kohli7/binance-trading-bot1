from bot.client import get_client
from bot.validators import validate_order
from loguru import logger

client = get_client()

def place_order(symbol, side, order_type, quantity):

    try:
        validate_order(symbol, side, order_type, quantity)

        order = client.futures_create_order(
            symbol=symbol,
            side=side,
            type=order_type,
            quantity=quantity
        )

        logger.info(f"Order placed successfully: {order}")

        return order

    except Exception as e:
        logger.error(f"Order failed: {str(e)}")
        return {"error": str(e)}
