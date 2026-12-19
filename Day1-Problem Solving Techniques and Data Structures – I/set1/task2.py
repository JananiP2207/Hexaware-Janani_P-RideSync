#Sorting Orders by Amount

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


# Step 2: Load the 50,000 records
orders = load_orders(r"C:\Users\Koki\Downloads\Daily Assignment\orders.csv")

print("Total records loaded:", len(orders))


# Step 3: Select 10,000 records for sorting
sample = orders[:10000]

print("Records used for sorting:", len(sample))

#Insertion Sort – O(n²)

def insertion_sort(orders):
    arr = orders.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j]["amount"] < key["amount"]:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr

#Merge Sort – O(n log n)

def merge_sort(orders):
    if len(orders) <= 1:
        return orders

    mid = len(orders) // 2

    left = merge_sort(orders[:mid])
    right = merge_sort(orders[mid:])

    return merge(left, right)


def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):

        if left[i]["amount"] >= right[j]["amount"]:
            result.append(left[i])
            i += 1

        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

#Compare all three sorting algorithms

import time

# Select 10,000 records
sample = orders[:10000]

# Insertion Sort
start = time.perf_counter()
insertion_result = insertion_sort(sample)
insertion_time = time.perf_counter() - start

# Merge Sort
start = time.perf_counter()
merge_result = merge_sort(sample)
merge_time = time.perf_counter() - start

# Built-in Sort
start = time.perf_counter()
builtin_result = sorted(
    sample,
    key=lambda x: x["amount"],
    reverse=True
)
builtin_time = time.perf_counter() - start

print("\n--- Sorting Benchmark ---")
print("Records:", len(sample))
print("Insertion Sort:", insertion_time, "seconds")
print("Merge Sort:", merge_time, "seconds")
print("Built-in Sort:", builtin_time, "seconds")

print("\nTop 5 Orders by Amount:")
for order in builtin_result[:5]:
    print(order)

# Verify that all three produce the same ordering
print("\nAll results match:",
      [x["amount"] for x in insertion_result] ==
      [x["amount"] for x in merge_result] ==
      [x["amount"] for x in builtin_result])
