
def linear_search(ids, target):
    comparisons = 0

    for i in range(len(ids)):
        comparisons += 1

        if ids[i] == target:
            return i, comparisons

    return -1, comparisons


def binary_search(ids, target):
    low = 0
    high = len(ids) - 1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        comparisons += 1

        if ids[mid] == target:
            return mid, comparisons
        elif target < ids[mid]:
            high = mid - 1
        else:
            low = mid + 1

    return -1, comparisons


# Create 100,000 sorted transaction IDs
transaction_ids = list(range(1, 100001))

n = len(transaction_ids)

# Best case: middle element
best_target = transaction_ids[(n - 1) // 2]

# Worst case: last element (for this binary-search implementation)
worst_target = transaction_ids[-1]

# Average case: test every existing ID
total_binary_comparisons = 0

for target in transaction_ids:
    _, count = binary_search(transaction_ids, target)
    total_binary_comparisons += count

average_binary = total_binary_comparisons / n

# Linear search comparison counts
linear_best = 1
linear_average = (n + 1) / 2
linear_worst = n

# Binary search best and worst
_, binary_best = binary_search(transaction_ids, best_target)
_, binary_worst = binary_search(transaction_ids, worst_target)

print("TOTAL TRANSACTION IDs:", n)

print("\nBINARY SEARCH")
print("Best case comparisons:", binary_best)
print("Average case comparisons:", round(average_binary, 2))
print("Worst case comparisons:", binary_worst)

print("\nLINEAR SEARCH")
print("Best case comparisons:", linear_best)
print("Average case comparisons:", linear_average)
print("Worst case comparisons:", linear_worst)

# Verify a sample transaction
target = 75000

index, count = binary_search(transaction_ids, target)

print("\nSEARCH RESULT")
if index != -1:
    print("Transaction ID found:", transaction_ids[index])
    print("Comparisons made:", count)
else:
    print("Transaction ID not found")
