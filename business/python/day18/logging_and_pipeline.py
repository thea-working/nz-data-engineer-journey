import logging
from collections import defaultdict

logging.basicConfig(
    filename="user_log_processor.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)


def process_orders(orders):
    logging.info("Start processing orders")

    valid_orders = []
    for order in orders:
        amount = order["amount"]

        if amount > 0:
            valid_orders.append(order)
        else:
            logging.warning(f"Invalid order: {order['order_id']}")

    logging.info(f"Processing completed. Valid orders:{len(valid_orders)}")
    return valid_orders


def clean_orders(orders):
    logging.info("Start processing orders")

    cleaned_orders = []
    invalid_orders = []
    for order in orders:
        if not order["user"]:
            invalid_orders.append(order)
            logging.warning(f"Invalid order, missing user: {order['order_id']}")
        elif order["amount"] <= 0:
            invalid_orders.append(order)
            logging.warning(f"Invalid order, invalid amount: {order['order_id']}")
        else:
            cleaned_orders.append(order)

    logging.info(f"Processing completed. "
                 f"Input orders:{len(orders)}. "
                 f"Cleaned orders:{len(cleaned_orders)}. "
                 f"Invalid orders:{len(invalid_orders)}")

    return cleaned_orders


def process_orders_with_logs(orders):
    logging.info("Start processing orders with logs")

    valid_orders = []
    invalid_orders = []

    for order in orders:
        try:
            amount = float(order["amount"])
        except TypeError, ValueError:
            logging.exception(f"Failed to process order {order['order_id']}")
            invalid_orders.append(order)
            continue

        order = order.copy()
        order["amount"] = amount
        valid_orders.append(order)

    logging.info(f"Processing completed. "
                 f"Valid orders:{len(valid_orders)}, "
                 f"Invalid orders:{len(invalid_orders)}. ")
    return valid_orders


def clean_user_orders(orders):
    logging.info("Start processing orders with logs")
    valid_orders = []

    for order in orders:
        user_id = order["user"].strip()
        if not user_id:
            logging.warning(f"Invalid user {order['order_id']}")
            continue

        try:
            amount = float(order["amount"])
            if amount <= 0:
                logging.warning(f"Invalid amount {order['order_id']}")
                continue
        except (TypeError, ValueError) as e:
            logging.error(
                f"Failed to process order {order['order_id']}: {e}"
            )
            continue

        if order["status"] != "completed":
            logging.info(f"Invalid order: {order['order_id']} non completed order")
            continue

        order = order.copy()
        order["user"] = user_id
        order["amount"] = amount
        valid_orders.append(order)

    return valid_orders


def calculate_user_sales(orders):
    user_sales = defaultdict(float)
    for order in orders:
        user_sales[order["user"]] += order["amount"]

    return user_sales


def run_pipeline(orders):
    logging.info("Pipeline start processing orders. ")
    cleaned_orders = clean_user_orders(orders)
    user_sales = calculate_user_sales(cleaned_orders)
    logging.info(f"Pipeline processing completed.\n"
                 f"Input records: {len(orders)}\n"
                 f"Valid records: {len(cleaned_orders)}\n"
                 f"Invalid records: {len(orders) - len(cleaned_orders)}\n"
                 f"Total sales: {sum(user_sales.values())}\n"
                 f"Number of users: {len(user_sales)}")
    return {
        "cleaned_orders": cleaned_orders,
        "user_sales": dict(user_sales)
    }


def main():
    orders = [
        {"order_id": 1, "amount": 120},
        {"order_id": 2, "amount": 80},
        {"order_id": 3, "amount": -10},
        {"order_id": 4, "amount": 200},
    ]

    valid_orders = process_orders(orders)
    print(valid_orders)
    print("-----------------------------------------------")

    orders = [
        {"order_id": 1, "user": "Alice", "amount": 120},
        {"order_id": 2, "user": "Bob", "amount": 80},
        {"order_id": 3, "user": "", "amount": 50},
        {"order_id": 4, "user": "David", "amount": -10},
    ]

    cleaned_orders = clean_orders(orders)
    print(cleaned_orders)
    print("------------------------------------------------")

    orders = [
        {"order_id": 1, "amount": "120"},
        {"order_id": 2, "amount": "80"},
        {"order_id": 3, "amount": "abc"},
        {"order_id": 4, "amount": None},
        {"order_id": 5, "amount": "200"},
    ]
    valid_orders = process_orders_with_logs(orders)
    print(valid_orders)
    print("------------------------------------------------")

    orders = [
        {"order_id": 1, "user": " Alice ", "amount": "120", "status": "completed"},
        {"order_id": 2, "user": "Bob", "amount": "80", "status": "completed"},
        {"order_id": 3, "user": "", "amount": "50", "status": "completed"},
        {"order_id": 4, "user": "David", "amount": "-10", "status": "completed"},
        {"order_id": 5, "user": "Alice", "amount": "200", "status": "completed"},
        {"order_id": 6, "user": "Bob", "amount": "abc", "status": "completed"},
        {"order_id": 7, "user": "Cindy", "amount": "150", "status": "cancelled"},
        {"order_id": 8, "user": "David", "amount": "90", "status": "completed"},
    ]

    result = run_pipeline(orders)
    print(result)


if __name__ == "__main__":
    main()
