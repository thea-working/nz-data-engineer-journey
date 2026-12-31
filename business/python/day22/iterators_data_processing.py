def process_orders(orders):
    iter_orders = iter(orders)
    cleaned_orders = []

    for order in iter_orders:
        amount = order["amount"]

        if order["status"] == "completed" and amount > 0:
            cleaned_orders.append({
                "order_id": order["order_id"],
                "amount": amount,
                "order_level": "high" if amount >= 150 else "normal"
            })

    return cleaned_orders


def main():
    orders = [101, 102, 103]
    order_iterator = iter(orders)
    print(next(order_iterator))
    print(next(order_iterator))
    print(next(order_iterator))
    # print(next(order_iterator))
    print("-----------------------------------")

    orders = [
        {"order_id": 101, "status": "completed", "amount": 120},
        {"order_id": 102, "status": "pending", "amount": 80},
        {"order_id": 103, "status": "completed", "amount": 200},
        {"order_id": 104, "status": "completed", "amount": 0},
        {"order_id": 105, "status": "completed", "amount": 150},
    ]

    cleaned_orders = process_orders(orders)
    print(cleaned_orders)


if __name__ == "__main__":
    main()
