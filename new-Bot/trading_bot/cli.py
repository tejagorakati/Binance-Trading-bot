import os
import argparse
import logging
from dotenv import load_dotenv

from binance.exceptions import (
    BinanceAPIException,
    BinanceRequestException
)

from bot.client import get_client
from bot.logging_config import setup_logging
from bot.validators import (
    validate_symbol,
    validate_side,
    validate_order_type,
    validate_positive_number
)

from bot.orders import (
    place_market_order,
    place_limit_order,
    place_stop_limit_order
)

from bot.utils import print_order_summary

load_dotenv()
setup_logging()

logger = logging.getLogger(__name__)


def main():

    parser = argparse.ArgumentParser(
        description="Binance Futures Trading Bot"
    )

    parser.add_argument(
        "--symbol",
        required=True,
        type=validate_symbol
    )

    parser.add_argument(
        "--side",
        required=True,
        type=validate_side
    )

    parser.add_argument(
        "--type",
        required=True,
        type=validate_order_type
    )

    parser.add_argument(
        "--quantity",
        required=True,
        type=lambda x:
        validate_positive_number(x, "Quantity")
    )

    parser.add_argument(
        "--price",
        type=float
    )

    parser.add_argument(
        "--stop-price",
        type=float
    )

    args = parser.parse_args()

    try:
        mock_mode = os.getenv("MOCK_MODE") == "True"

        if mock_mode:
            order = {
                "symbol": args.symbol,
                "side": args.side,
                "type": args.type,
                "orderId": 123456789,
                "status": "FILLED",
                "executedQty": args.quantity,
                "price": args.price if args.price else "MARKET"
            }

            logger.info("Running in MOCK MODE")

        else:
            logger.info(
                f"Initializing Binance Futures client..."
            )

            client = get_client()

            logger.info(
                f"Sending order | "
                f"Symbol={args.symbol} | "
                f"Side={args.side} | "
                f"Type={args.type}"
            )

            if args.type == "MARKET":

                order = place_market_order(
                    client,
                    args.symbol,
                    args.side,
                    args.quantity
                )

            elif args.type == "LIMIT":

                if args.price is None:
                    raise ValueError(
                        "LIMIT order requires --price"
                    )

                order = place_limit_order(
                    client,
                    args.symbol,
                    args.side,
                    args.quantity,
                    args.price
                )

            elif args.type == "STOP":

                if (
                    args.price is None or
                    args.stop_price is None
                ):
                    raise ValueError(
                        "STOP order requires "
                        "--price and --stop-price"
                    )

                order = place_stop_limit_order(
                    client,
                    args.symbol,
                    args.side,
                    args.quantity,
                    args.price,
                    args.stop_price
                )

        print_order_summary(order)

        logger.info(
            f"Order successful | "
            f"OrderID={order.get('orderId')}"
        )

    except BinanceAPIException as e:

        logger.error(f"Binance API Error: {e}")

        print(f"\nBinance API Error: {e}")

    except BinanceRequestException as e:

        logger.error(f"Network Error: {e}")

        print(f"\nNetwork Error: {e}")

    except Exception as e:

        logger.exception("Unexpected Error")

        print(f"\nUnexpected Error: {e}")


if __name__ == "__main__":
    main()