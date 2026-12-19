#Selection Sort and Quick Sort

import random
import time
from datetime import datetime, timedelta


# Generate sample hospital appointments
def generate_appointments(size):
    appointments = []
    start_time = datetime(2026, 12, 18, 8, 0, 0)

    for i in range(size):
        arrival = start_time + timedelta(
            minutes=random.randint(0, 600)
        )

        appointments.append({
            "patientId": i + 1,
            "urgency": random.randint(1, 5),
            "arrivalTime": arrival.strftime("%Y-%m-%d %H:%M:%S")
        })

    return appointments


# Sorting key:
# Higher urgency first, earlier arrival first
def sort_key(appointment):
    return (
        -appointment["urgency"],
        appointment["arrivalTime"]
    )


# Selection Sort
def selection_sort(data):
    arr = data.copy()
    swaps = 0

    for i in range(len(arr)):
        best = i

        for j in range(i + 1, len(arr)):
            if sort_key(arr[j]) < sort_key(arr[best]):
                best = j

        if best != i:
            arr[i], arr[best] = arr[best], arr[i]
            swaps += 1

    return arr, swaps


# Quick Sort
def quick_sort(data):
    arr = data.copy()
    swaps = [0]

    def partition(low, high):
        pivot = sort_key(arr[high])
        i = low - 1

        for j in range(low, high):
            if sort_key(arr[j]) <= pivot:
                i += 1

                if i != j:
                    arr[i], arr[j] = arr[j], arr[i]
                    swaps[0] += 1

        if i + 1 != high:
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            swaps[0] += 1

        return i + 1

    def quick_sort_recursive(low, high):
        if low < high:
            pivot_index = partition(low, high)

            quick_sort_recursive(low, pivot_index - 1)
            quick_sort_recursive(pivot_index + 1, high)

    quick_sort_recursive(0, len(arr) - 1)

    return arr, swaps[0]


# Main program
appointments = generate_appointments(1000)

print("TOTAL APPOINTMENTS:", len(appointments))

# Selection Sort benchmark
start = time.perf_counter()
selection_result, selection_swaps = selection_sort(appointments)
selection_time = time.perf_counter() - start

# Quick Sort benchmark
start = time.perf_counter()
quick_result, quick_swaps = quick_sort(appointments)
quick_time = time.perf_counter() - start

# Built-in sort for verification
builtin_result = sorted(appointments, key=sort_key)

print("\nSELECTION SORT")
print("Execution Time:", round(selection_time, 6), "seconds")
print("Number of Swaps:", selection_swaps)

print("\nQUICK SORT")
print("Execution Time:", round(quick_time, 6), "seconds")
print("Number of Swaps:", quick_swaps)

print("\nSORTING VERIFICATION")
print("Selection Sort Correct:",
      selection_result == builtin_result)

print("Quick Sort Correct:",
      quick_result == builtin_result)

print("\nFIRST 5 SORTED APPOINTMENTS")
for appointment in quick_result[:5]:
    print(appointment)
