def print_order_summary(order):

    print("\n======================================")
    print("         ORDER SUCCESSFUL")
    print("======================================")

    print(f"Symbol        : {order.get('symbol')}")
    print(f"Side          : {order.get('side')}")
    print(f"Type          : {order.get('type')}")
    print(f"Order ID      : {order.get('orderId')}")
    print(f"Status        : {order.get('status')}")
    print(f"Executed Qty  : {order.get('executedQty')}")
    print(f"Price         : {order.get('price')}")

    print("======================================\n")