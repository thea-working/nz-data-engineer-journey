def clean_users(users):
    user_dict = {}

    for user in users:
        user_id = user["user_id"]
        if user_id not in user_dict:
            user_dict[user_id] = user
        elif user["updated_at"] > user_dict[user_id]["updated_at"]:
            user_dict[user_id] = user

    cleaned_users = list(user_dict.values())

    return cleaned_users


def aggregate_orders(orders):
    customer_orders = {}

    for order in orders:
        customer_id = order["customer_id"]
        amount = order["amount"]
        status = order["status"]

        if customer_id not in customer_orders:
            customer_orders[customer_id] = {
                "customer_id": customer_id,
                "total_orders": 0,
                "completed_orders": 0,
                "cancelled_orders": 0,
                "pending_orders": 0,
                "total_amount": 0
            }

        customer = customer_orders[customer_id]

        customer["total_orders"] += 1
        customer["completed_orders"] += int(status == "completed")
        customer["cancelled_orders"] += int(status == "cancelled")
        customer["pending_orders"] += int(status == "pending")
        customer["total_amount"] += amount

    return list(customer_orders.values())


def process_api_response(api_response):
    result = []

    if not isinstance(api_response, dict):
        return result

    if api_response.get("status") != "success":
        return result

    data = api_response.get("data")
    if not isinstance(data, dict):
        return result

    orders = data.get("orders")
    if not isinstance(orders, list):
        return result

    for order in orders:
        if not isinstance(order, dict):
            continue

        if order.get("status") != "completed":
            continue

        try:
            order_id = order["id"]
            customer_name = order["customer"]["name"]
            amount = order["amount"]

            if not isinstance(customer_name, str):
                continue

            if not isinstance(amount, (int, float)) or isinstance(amount, bool):
                continue

            result.append({
                "order_id": order_id,
                "customer_name": customer_name.strip(),
                "amount": amount
            })

        except (KeyError, TypeError, AttributeError):
            continue

    return result


def main():
    users = [
        {"user_id": 101, "name": "Alice", "updated_at": "2026-12-20"},
        {"user_id": 102, "name": "Bob", "updated_at": "2026-12-21"},
        {"user_id": 101, "name": "Alice", "updated_at": "2026-12-25"},
        {"user_id": 103, "name": "Charlie", "updated_at": "2026-12-22"},
        {"user_id": 102, "name": "Bob", "updated_at": "2026-12-18"},
    ]

    cleaned_users = clean_users(users)
    print(cleaned_users)
    print("-------------------------------------------------")

    orders = [
        {"order_id": 1, "customer_id": 101, "amount": 120, "status": "completed"},
        {"order_id": 2, "customer_id": 102, "amount": 80, "status": "pending"},
        {"order_id": 3, "customer_id": 101, "amount": 200, "status": "completed"},
        {"order_id": 4, "customer_id": 103, "amount": 150, "status": "cancelled"},
        {"order_id": 5, "customer_id": 102, "amount": 100, "status": "completed"},
        {"order_id": 6, "customer_id": 101, "amount": 50, "status": "pending"},
    ]
    aggregated_orders = aggregate_orders(orders)
    print(aggregated_orders)
    print("-------------------------------------------------")

    api_response = {
        "status": "success",
        "data": {
            "orders": [
                {
                    "id": 1001,
                    "status": "completed",
                    "amount": 250,
                    "customer": {"name": " Alice "}
                },
                {
                    "id": 1002,
                    "status": "pending",
                    "amount": 180,
                    "customer": {"name": " Bob "}
                },
                {
                    "id": 1003,
                    "status": "completed",
                    "amount": 320,
                    "customer": {"name": " Charlie "}
                },
                {
                    "id": 1004,
                    "status": "cancelled",
                    "amount": 100,
                    "customer": {"name": " David "}
                }
            ]
        }
    }

    cleaned_response = process_api_response(api_response)
    print(cleaned_response)


if __name__ == "__main__":
    main()
