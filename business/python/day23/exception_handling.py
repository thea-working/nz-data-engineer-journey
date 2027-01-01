def process_orders(orders):
    cleaned_orders = []
    for order in orders:

        try:
            amount = float(order["amount"])
            cleaned_orders.append({
                "order_id": order["order_id"],
                "amount": amount
            }
            )
        except (TypeError, ValueError) as e:
            continue

    return cleaned_orders


def clean_orders(orders):
    valid_orders = []
    invalid_orders = []
    for order in orders:
        try:
            amount = float(order["amount"])
            if amount > 0:
                valid_orders.append({
                    "order_id": order["order_id"],
                    "amount": amount
                }
                )
            else:
                invalid_orders.append({
                    "order_id": order["order_id"],
                    "reason": "金额不大于 0"
                })
        except (TypeError, ValueError) as e:
            invalid_orders.append({
                "order_id": order["order_id"],
                "error": "转换失败"
            })
            continue

    return valid_orders, invalid_orders


def main():
    orders = [
        {"order_id": 101, "amount": "120.5"},
        {"order_id": 102, "amount": "invalid"},
        {"order_id": 103, "amount": "200"},
        {"order_id": 104, "amount": None},
        {"order_id": 105, "amount": "80.5"}
    ]

    cleaned_orders = process_orders(orders)
    print(cleaned_orders)
    print("---------------------------------------")

    orders = [
        {"order_id": 101, "amount": "120.5"},
        {"order_id": 102, "amount": "invalid"},
        {"order_id": 103, "amount": "200"},
        {"order_id": 104, "amount": None},
        {"order_id": 105, "amount": "80.5"},
        {"order_id": 106, "amount": "-50"}
    ]

    valid_orders, invalid_orders = clean_orders(orders)
    print(valid_orders)
    print(invalid_orders)


if __name__ == "__main__":
    main()
