
import csv
import random
from datetime import datetime, timedelta

# Generate 50,000 orders
total_orders = 50000

with open("orders.csv", "w", newline="") as file:

    writer = csv.writer(file)

    # CSV column names
    writer.writerow([
        "orderId",
        "customerId",
        "amount",
        "createdAt"
    ])

    start_date = datetime(2026, 12, 1, 9, 0, 0)

    # Shuffle IDs to create unsorted input
    order_ids = list(range(1001, 1001 + total_orders))
    random.shuffle(order_ids)

    for order_id in order_ids:

        customer_id = "C" + str(random.randint(100, 9999))

        amount = round(random.uniform(100, 10000), 2)

        created_at = start_date + timedelta(
            seconds=random.randint(0, 86400)
        )

        writer.writerow([
            order_id,
            customer_id,
            amount,
            created_at.strftime("%Y-%m-%d %H:%M:%S")
        ])

print("Successfully generated orders.csv!")
print("Total records:", total_orders)
