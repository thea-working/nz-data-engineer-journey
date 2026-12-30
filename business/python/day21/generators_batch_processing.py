def batch_orders(orders, batch_size):
    batch = []
    for order in orders:
        batch.append(order)

        if len(batch) == batch_size:
            yield batch
            batch = []

    if batch:
        yield batch


def process_orders(orders):
    for order in orders:
        if order["status"] != "completed" or order["amount"] <= 0:
            continue

        amount = order["amount"]
        order_level = "high" if amount >= 150 else "normal"

        yield {
            "order_id": order["order_id"],
            "amount": amount,
            "order_level": order_level
        }


def main():
    orders = [
        {"order_id": 1, "amount": 100},
        {"order_id": 2, "amount": 200},
        {"order_id": 3, "amount": 150},
        {"order_id": 4, "amount": 300},
        {"order_id": 5, "amount": 250},
        {"order_id": 6, "amount": 180},
        {"order_id": 7, "amount": 400}
    ]

    for batch in batch_orders(orders, 3):
        print(batch)

    print("-------------------------------------------------")

    orders = [
        {"order_id": 1, "status": "completed", "amount": 120},
        {"order_id": 2, "status": "pending", "amount": 80},
        {"order_id": 3, "status": "completed", "amount": 200},
        {"order_id": 4, "status": "cancelled", "amount": 50},
        {"order_id": 5, "status": "completed", "amount": 150},
        {"order_id": 6, "status": "completed", "amount": -10}
    ]

    for order in process_orders(orders):
        print(order)


if __name__ == "__main__":
    main()
