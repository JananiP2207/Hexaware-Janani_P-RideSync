
import csv
import time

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


# Step 2: Linear Search
def linear_search(orders, target):
    for order in orders:
        if order["orderId"] == target:
            return order

    return None


# Step 3: Binary Search
def binary_search(orders, target):
    low = 0
    high = len(orders) - 1

    while low <= high:
        mid = (low + high) // 2

        if orders[mid]["orderId"] == target:
            return orders[mid]

        elif orders[mid]["orderId"] < target:
            low = mid + 1

        else:
            high = mid - 1

    return None


# Step 4: Load 50,000 orders
orders = load_orders(r"C:\Users\Koki\Downloads\Daily Assignment\orders.csv")

print("Total orders:", len(orders))

# Step 5: Search for an order
target_id = 1004

result = linear_search(orders, target_id)
print("\nLinear Search Result:", result)

# Binary search requires sorted data
sorted_orders = sorted(orders, key=lambda x: x["orderId"])

result = binary_search(sorted_orders, target_id)
print("Binary Search Result:", result)


# Step 6: Benchmark both algorithms
# Use 1000 different order IDs for testing
targets = [
    orders[i]["orderId"]
    for i in range(0, len(orders), max(1, len(orders) // 1000))
][:1000]

start = time.perf_counter()

for target in targets:
    linear_search(orders, target)

linear_time = time.perf_counter() - start

start = time.perf_counter()

for target in targets:
    binary_search(sorted_orders, target)

binary_time = time.perf_counter() - start

print("\n--- Benchmark Results ---")
print("Number of records:", len(orders))
print("Number of searches:", len(targets))
print("Linear Search Time:", linear_time, "seconds")
print("Binary Search Time:", binary_time, "seconds")
