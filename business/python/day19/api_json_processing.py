def process_api_response(api_response):
    processed_orders = []
    status = api_response["status"]
    if status == "success":
        orders = api_response["data"]["orders"]
        for order in orders:
            if order["status"] == "completed":
                order_id = order["id"]
                customer_name = order["customer"]["name"].strip()
                amount = order["amount"]
                processed_orders.append(
                    {"order_id": order_id,
                     "customer_name": customer_name,
                     "amount": amount
                     }
                )

    return processed_orders


def main():
    api_response = {
        "status": "success",
        "data": {
            "total": 4,
            "orders": [
                {"id": 101, "customer": {"name": " Alice "},
                 "amount": 120, "status": "completed"},
                {"id": 102, "customer": {"name": "Bob"},
                 "amount": 80, "status": "completed"},
                {"id": 103, "customer": {"name": "Cindy"},
                 "amount": 50, "status": "cancelled"},
                {"id": 104, "customer": {"name": "David"},
                 "amount": 200, "status": "completed"}
            ]
        }
    }

    processed_orders = process_api_response(api_response)
    print(processed_orders)


if __name__ == "__main__":
    main()
