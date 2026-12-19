# Hash Table with Chaining and Built-in Dictionary

import time


# Custom Hash Table using Separate Chaining
class HashTable:

    def __init__(self, size):
        self.size = size
        self.table = [[] for _ in range(size)]

    # Hash function
    def hash_function(self, key):
        return sum(ord(char) for char in key) % self.size

    # Insert key-value pair
    def insert(self, key, value):
        index = self.hash_function(key)

        # Check whether key already exists
        for item in self.table[index]:
            if item[0] == key:
                item[1] = value
                return

        self.table[index].append([key, value])

    # Search for a key
    def search(self, key):
        index = self.hash_function(key)

        for item in self.table[index]:
            if item[0] == key:
                return item[1]

        return None

    # Display hash table
    def display(self):
        for index, bucket in enumerate(self.table):
            print("Bucket", index, ":", bucket)


# ----------------------------------
# PART 1: Demonstrate Hashing
# ----------------------------------

print("CUSTOM HASH TABLE WITH CHAINING")

custom_table = HashTable(5)

# These keys are chosen to demonstrate collisions
sample_products = {
    "SKU101": "Laptop",
    "SKU110": "Mobile",
    "SKU102": "Headphones",
    "SKU111": "Keyboard",
    "SKU103": "Mouse"
}

for sku, product in sample_products.items():
    custom_table.insert(sku, product)

custom_table.display()

print("\nSEARCHING IN CUSTOM HASH TABLE")

search_sku = "SKU101"
print(search_sku, ":", custom_table.search(search_sku))

search_sku = "SKU999"
print(search_sku, ":", custom_table.search(search_sku))


# ----------------------------------
# PART 2: Built-in Dictionary
# ----------------------------------

print("\nBUILT-IN PYTHON DICTIONARY")

product_dict = {}

for sku, product in sample_products.items():
    product_dict[sku] = product

print("SKU101:", product_dict.get("SKU101"))
print("SKU999:", product_dict.get("SKU999", "Product not found"))


# ----------------------------------
# PART 3: Performance Comparison
# ----------------------------------

print("\nLOOKUP PERFORMANCE COMPARISON")

total_skus = 100000

# Generate 100,000 unique SKUs
large_products = {}

for i in range(total_skus):
    sku = "SKU" + str(i)
    large_products[sku] = "Product" + str(i)

# Create custom hash table
large_hash_table = HashTable(200003)

for sku, product in large_products.items():
    large_hash_table.insert(sku, product)

# Search keys
search_keys = [
    "SKU100",
    "SKU25000",
    "SKU50000",
    "SKU75000",
    "SKU99999"
]

# Custom hash table lookup
start = time.perf_counter()

for key in search_keys:
    large_hash_table.search(key)

custom_time = time.perf_counter() - start

# Built-in dictionary lookup
start = time.perf_counter()

for key in search_keys:
    large_products.get(key)

dict_time = time.perf_counter() - start

print("Total SKUs:", total_skus)
print("Number of lookups:", len(search_keys))

print("Custom Hash Table Time:", custom_time, "seconds")
print("Built-in Dictionary Time:", dict_time, "seconds")

print("\nCONCLUSION:")
print("Python dictionary is generally faster because it is highly optimized.")
print("Both approaches provide average O(1) lookup time.")
