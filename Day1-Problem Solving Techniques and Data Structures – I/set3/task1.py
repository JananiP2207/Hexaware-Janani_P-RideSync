#Linear Search vs Binary Search

import time
import random


# Generate 20,000 patient records
def generate_patients():
    patients = []

    for i in range(1, 20001):
        patients.append({
            "patientId": i,
            "name": "Patient_" + str(i),
            "age": random.randint(1, 90)
        })

    return patients


# Linear Search
def linear_search(patients, target):
    for patient in patients:
        if patient["patientId"] == target:
            return patient

    return None


# Binary Search
def binary_search(patients, target):
    low = 0
    high = len(patients) - 1

    while low <= high:
        mid = (low + high) // 2

        if patients[mid]["patientId"] == target:
            return patients[mid]

        elif target < patients[mid]["patientId"]:
            high = mid - 1

        else:
            low = mid + 1

    return None


# Main Program
patients = generate_patients()

# Generate 1000 patient IDs to search
search_ids = [
    random.randint(1, 20000)
    for _ in range(1000)
]

# Linear Search Benchmark
start = time.perf_counter()

for patient_id in search_ids:
    linear_search(patients, patient_id)

linear_time = time.perf_counter() - start


# Binary Search Benchmark
start = time.perf_counter()

for patient_id in search_ids:
    binary_search(patients, patient_id)

binary_time = time.perf_counter() - start


# Display Results
print("TOTAL PATIENT RECORDS:", len(patients))
print("TOTAL SEARCH OPERATIONS:", len(search_ids))

print("\nLINEAR SEARCH TIME:",
      round(linear_time, 6), "seconds")

print("BINARY SEARCH TIME:",
      round(binary_time, 6), "seconds")


# Verify sample search
target = 15000

print("\nSEARCH RESULT")

result = binary_search(patients, target)

if result:
    print("Patient Found:", result)
else:
    print("Patient Not Found")
