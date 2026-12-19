#Divide and Conquer – Maximum and Minimum

import random
import time


# Generate sample transaction amounts
def generate_transactions(size):
    return [round(random.uniform(100, 100000), 2)
            for _ in range(size)]


# --------------------------------
# BRUTE FORCE APPROACH
# --------------------------------

def brute_force(arr):
    minimum = arr[0]
    maximum = arr[0]

    for amount in arr:
        if amount < minimum:
            minimum = amount

        if amount > maximum:
            maximum = amount

    return minimum, maximum


# --------------------------------
# DIVIDE AND CONQUER APPROACH
# --------------------------------

def divide_conquer(arr, low, high):

    # Base case: only one element
    if low == high:
        return arr[low], arr[low]

    # Base case: two elements
    if high == low + 1:
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        else:
            return arr[high], arr[low]

    # Divide the array into two halves
    mid = (low + high) // 2

    left_min, left_max = divide_conquer(arr, low, mid)
    right_min, right_max = divide_conquer(arr, mid + 1, high)

    # Combine the results
    minimum = min(left_min, right_min)
    maximum = max(left_max, right_max)

    return minimum, maximum


# --------------------------------
# MAIN PROGRAM
# --------------------------------

transactions = generate_transactions(100000)

print("TOTAL TRANSACTIONS:", len(transactions))


# Brute Force Execution
start = time.perf_counter()

brute_min, brute_max = brute_force(transactions)

brute_time = time.perf_counter() - start


# Divide and Conquer Execution
start = time.perf_counter()

dc_min, dc_max = divide_conquer(
    transactions, 0, len(transactions) - 1
)

dc_time = time.perf_counter() - start


# Display results
print("\nBRUTE FORCE RESULT")
print("Minimum Amount:", brute_min)
print("Maximum Amount:", brute_max)
print("Execution Time:", round(brute_time, 6), "seconds")


print("\nDIVIDE AND CONQUER RESULT")
print("Minimum Amount:", dc_min)
print("Maximum Amount:", dc_max)
print("Execution Time:", round(dc_time, 6), "seconds")


# Verify results
print("\nVERIFICATION")

if brute_min == dc_min and brute_max == dc_max:
    print("Both methods produced the same result.")
else:
    print("Results do not match.")
