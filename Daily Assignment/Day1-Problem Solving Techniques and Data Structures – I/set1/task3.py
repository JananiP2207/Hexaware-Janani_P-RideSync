#Detect Duplicate Orders Using a Hash Set

import csv
from datetime import datetime

# Step 1: Load orders from CSV
def load_orders(filename):
    orders = []

    with open(filename, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            orders.append({
                "orderId": int(row["orderId"]),
                "customerId": row["customerId"],
                "amount": float(row["amount"]),
                "createdAt": row["createdAt"]
            })

    return orders


# Step 2: Detect duplicate orders using Hash Set
def detect_duplicates(orders):

    seen = set()
    duplicates = []

    for order in orders:

        # Convert string into datetime
        created_time = datetime.strptime(
            order["createdAt"],
            "%Y-%m-%d %H:%M:%S"
        )

        # Extract date and hour and minute
        minute = created_time.replace(
            second=0,
            microsecond=0
        )

        # Create a unique key
        key = (
            order["customerId"],
            order["amount"],
            minute
        )

        # Check whether the key already exists
        if key in seen:
            duplicates.append(order)

        else:
            seen.add(key)

    return duplicates


# Step 3: Load the dataset
orders = load_orders(r"C:\Users\Koki\Downloads\Daily Assignment\orders.csv")

print("Total orders loaded:", len(orders))


# Step 4: Find duplicate orders
duplicates = detect_duplicates(orders)


# Step 5: Display results
print("\n--- Duplicate Order Detection ---")

print("Total duplicate orders:", len(duplicates))

if len(duplicates) > 0:

    print("\nDuplicate Orders:")

    for order in duplicates:
        print(
            "Order ID:", order["orderId"],
            "| Customer ID:", order["customerId"],
            "| Amount:", order["amount"],
            "| Created At:", order["createdAt"]
        )

else:
    print("No duplicate orders found.")

