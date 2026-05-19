from decimal import Decimal
import argparse


def validate_symbol(symbol):

    symbol = symbol.upper()

    if not symbol.endswith("USDT"):
        raise argparse.ArgumentTypeError(
            "Only USDT-M symbols supported."
        )

    return symbol


def validate_side(side):

    side = side.upper()

    if side not in ["BUY", "SELL"]:
        raise argparse.ArgumentTypeError(
            "Side must be BUY or SELL"
        )

    return side


def validate_order_type(order_type):

    order_type = order_type.upper()

    allowed = ["MARKET", "LIMIT", "STOP"]

    if order_type not in allowed:
        raise argparse.ArgumentTypeError(
            f"Allowed order types: {allowed}"
        )

    return order_type


def validate_positive_number(value, field):

    number = Decimal(str(value))

    if number <= 0:
        raise argparse.ArgumentTypeError(
            f"{field} must be positive."
        )

    return float(number)