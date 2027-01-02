from collections import defaultdict, Counter


def compare_users(source_a, source_b):
    ids_a = {user["user_id"] for user in source_a}
    ids_b = {user["user_id"] for user in source_b}

    common_ids = ids_a.intersection(ids_b)
    users_b = {
        user["user_id"]: user
        for user in source_b
    }

    duplicate_users = []
    new_users = []

    for user_id in users_b:
        if user_id in common_ids:
            duplicate_users.append(users_b[user_id])
        else:
            new_users.append(users_b[user_id])

    return duplicate_users, new_users


def summarize_orders(orders):
    customer_status = defaultdict(Counter)

    for order in orders:
        customer_status[order["customer_id"]][order["status"]] += 1

    return {
        customer_id: {
            "total_orders": sum(count.values()),
            "status_counts": dict(count)
        }
        for customer_id, count in customer_status.items()
    }


def main():
    source_a = [
        {"user_id": 101, "name": "Alice"},
        {"user_id": 102, "name": "Bob"},
        {"user_id": 103, "name": "Charlie"},
        {"user_id": 104, "name": "David"}
    ]

    source_b = [
        {"user_id": 103, "name": "Charlie"},
        {"user_id": 104, "name": "David"},
        {"user_id": 105, "name": "Emma"},
        {"user_id": 106, "name": "Frank"}
    ]
    duplicate_users, new_users = compare_users(source_a, source_b)
    print(duplicate_users)
    print(new_users)
    print("--------------------------------------------------------")

    orders = [
        {"order_id": 1, "customer_id": 101, "status": "completed"},
        {"order_id": 2, "customer_id": 101, "status": "pending"},
        {"order_id": 3, "customer_id": 102, "status": "completed"},
        {"order_id": 4, "customer_id": 101, "status": "completed"},
        {"order_id": 5, "customer_id": 102, "status": "cancelled"},
        {"order_id": 6, "customer_id": 103, "status": "pending"},
        {"order_id": 7, "customer_id": 103, "status": "completed"},
    ]

    customer_orders = summarize_orders(orders)
    print(customer_orders)


if __name__ == "__main__":
    main()
