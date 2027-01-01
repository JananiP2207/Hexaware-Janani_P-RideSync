#Insertion Sort and Merge Sort

import random
import time
from datetime import datetime, timedelta

# Generate sample banking transactions
def generate_transactions(size):
    transactions = []
    start_date = datetime(2026, 1, 1)

    for i in range(size):
        random_days = random.randint(0, 30)
        random_seconds = random.randint(0, 86399)

        transaction_date = start_date + timedelta(
            days=random_days,
            seconds=random_seconds
        )

        transactions.append({
            "transactionId": i + 1,
            "accountId": "ACC" + str(random.randint(100, 999)),
            "amount": round(random.uniform(100, 50000), 2),
            "date": transaction_date.strftime("%Y-%m-%d %H:%M:%S")
        })

    return transactions

# Insertion Sort
def insertion_sort(data):
    arr = data.copy()

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j]["date"] > key["date"]:
            arr[j + 1] = arr[j]
            j -= 1

        arr[j + 1] = key

    return arr

# Merge Sort
def merge_sort(data):
    if len(data) <= 1:
        return data

    mid = len(data) // 2

    left = merge_sort(data[:mid])
    right = merge_sort(data[mid:])

    return merge(left, right)

def merge(left, right):
    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        # <= preserves stability when dates are equal
        if left[i]["date"] <= right[j]["date"]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result

# Check whether the sort is stable
def check_stability(sorted_data):
    date_positions = {}

    for transaction in sorted_data:
        date = transaction["date"]
        transaction_id = transaction["transactionId"]

        if date not in date_positions:
            date_positions[date] = []

        date_positions[date].append(transaction_id)

    for ids in date_positions.values():
        if ids != sorted(ids):
            return False

    return True

# Main program
transactions = generate_transactions(10000)

print("TOTAL TRANSACTIONS:", len(transactions))

# Insertion Sort benchmark
start = time.perf_counter()
insertion_result = insertion_sort(transactions)
insertion_time = time.perf_counter() - start

# Merge Sort benchmark
start = time.perf_counter()
merge_result = merge_sort(transactions)
merge_time = time.perf_counter() - start

# Built-in sort for verification
builtin_result = sorted(transactions, key=lambda x: x["date"])

print("\nEXECUTION TIME")
print("Insertion Sort:", round(insertion_time, 6), "seconds")
print("Merge Sort:", round(merge_time, 6), "seconds")

print("\nSORTING VERIFICATION")
print("Insertion Sort correct:",
      [x["date"] for x in insertion_result] ==
      [x["date"] for x in builtin_result])

print("Merge Sort correct:",
      [x["date"] for x in merge_result] ==
      [x["date"] for x in builtin_result])

print("\nSTABILITY CHECK")
print("Insertion Sort stable:", check_stability(insertion_result))
print("Merge Sort stable:", check_stability(merge_result))

print("\nFIRST 5 SORTED TRANSACTIONS")
for transaction in merge_result[:5]:
    print(transaction)