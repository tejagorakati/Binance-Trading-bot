from binance.client import Client


def place_market_order(
    client,
    symbol,
    side,
    quantity
):

    return client.futures_create_order(
        symbol=symbol,
        side=side,
        type=Client.ORDER_TYPE_MARKET,
        quantity=quantity
    )


def place_limit_order(
    client,
    symbol,
    side,
    quantity,
    price
):

    return client.futures_create_order(
        symbol=symbol,
        side=side,
        type=Client.ORDER_TYPE_LIMIT,
        timeInForce=Client.TIME_IN_FORCE_GTC,
        quantity=quantity,
        price=str(price)
    )


# BONUS FEATURE
def place_stop_limit_order(
    client,
    symbol,
    side,
    quantity,
    price,
    stop_price
):

    return client.futures_create_order(
        symbol=symbol,
        side=side,
        type='STOP',
        timeInForce='GTC',
        quantity=quantity,
        price=str(price),
        stopPrice=str(stop_price)
    )