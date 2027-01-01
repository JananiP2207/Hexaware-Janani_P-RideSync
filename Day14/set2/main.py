
from collections import deque
from functools import total_ordering
from typing import TypeVar, Generic


# --------------------------------------------------
# TASK 1: Inventory using dictionary
# Add, update, remove and low-stock listing
# --------------------------------------------------

class InventoryManager:

    def __init__(self):
        self.inventory = {}

    def add_product(self, product):
        if product.sku in self.inventory:
            print("Product already exists:", product.sku)
        else:
            self.inventory[product.sku] = product
            print("Added:", product.name)

    def update_stock(self, sku, quantity):
        if sku in self.inventory:
            self.inventory[sku].quantity = quantity
            print("Updated stock:", sku)
        else:
            print("Product not found:", sku)

    def remove_product(self, sku):
        if sku in self.inventory:
            removed = self.inventory.pop(sku)
            print("Removed:", removed.name)
        else:
            print("Product not found:", sku)

    def low_stock_products(self, limit=10):
        return [
            product for product in self.inventory.values()
            if product.quantity < limit
        ]


# --------------------------------------------------
# TASK 2: Product class and total_ordering
# --------------------------------------------------

@total_ordering
class Product:

    def __init__(self, sku, name, category, quantity, price):
        self.sku = sku
        self.name = name
        self.category = category
        self.quantity = quantity
        self.price = price

    def __eq__(self, other):
        if not isinstance(other, Product):
            return NotImplemented
        return self.sku == other.sku

    def __lt__(self, other):
        if not isinstance(other, Product):
            return NotImplemented

        return (
            self.category,
            -self.quantity,
            self.name.lower()
        ) < (
            other.category,
            -other.quantity,
            other.name.lower()
        )

    def __str__(self):
        return (
            f"{self.sku} | {self.name} | {self.category} | "
            f"Stock: {self.quantity} | Price: Rs.{self.price}"
        )

    def __repr__(self):
        return f"Product({self.sku}, {self.name})"


print("TASK 1: INVENTORY MANAGEMENT")

manager = InventoryManager()

products = [
    Product("P101", "Laptop", "Electronics", 15, 55000),
    Product("P102", "Mouse", "Electronics", 8, 600),
    Product("P103", "Keyboard", "Electronics", 20, 1200),
    Product("P104", "Chair", "Furniture", 5, 3500),
    Product("P105", "Desk", "Furniture", 12, 7000),
    Product("P106", "Notebook", "Stationery", 7, 80),
    Product("P107", "Pen", "Stationery", 50, 20)
]

for product in products:
    manager.add_product(product)

print("\nAll products:")
for product in manager.inventory.values():
    print(product)

print("\nUpdating stock:")
manager.update_stock("P102", 25)

print("\nRemoving product:")
manager.remove_product("P107")

print("\nLow-stock products:")
for product in manager.low_stock_products():
    print(product)


# --------------------------------------------------
# TASK 2: Sort products using tuple key
# Demonstrate total_ordering
# --------------------------------------------------

print("\nTASK 2: PRODUCT SORTING")

sorted_products = sorted(
    manager.inventory.values(),
    key=lambda product: (
        product.category,
        -product.quantity,
        product.name.lower()
    )
)

print("Sorted products:")
for product in sorted_products:
    print(product)

print("\nUsing total_ordering:")
print("P101 < P104:", products[0] < products[3])
print("P101 > P104:", products[0] > products[3])
print("P101 == P101:", products[0] == products[0])


# --------------------------------------------------
# TASK 3: Recent activity using deque
# Keep only the last 10 movements
# --------------------------------------------------

print("\nTASK 3: RECENT STOCK ACTIVITY")

activity_log = deque(maxlen=10)

movements = [
    "P101: Stock added 5",
    "P102: Stock reduced 2",
    "P103: Stock added 10",
    "P104: Stock reduced 1",
    "P105: Stock added 3",
    "P106: Stock reduced 2",
    "P101: Stock reduced 1",
    "P102: Stock added 4",
    "P103: Stock reduced 3",
    "P104: Stock added 2",
    "P105: Stock reduced 1",
    "P106: Stock added 5"
]

for movement in movements:
    activity_log.append(movement)

print("Last 10 stock movements:")
for activity in activity_log:
    print(activity)


# --------------------------------------------------
# TASK 4: Generic Repository using TypeVar and Generic
# Use it for Product and Supplier
# --------------------------------------------------

T = TypeVar("T")


class Repository(Generic[T]):

    def __init__(self):
        self.items = []

    def add(self, item: T):
        self.items.append(item)

    def get_all(self):
        return self.items

    # Correctly placed INSIDE the Repository class
    def find_by_id(self, item_id):
        for item in self.items:

            if getattr(item, "sku", None) == item_id:
                return item

            if getattr(item, "supplier_id", None) == item_id:
                return item

        return None


class Supplier:

    def __init__(self, supplier_id, name):
        self.supplier_id = supplier_id
        self.name = name

    def __str__(self):
        return f"{self.supplier_id} - {self.name}"


print("\nTASK 4: GENERIC REPOSITORY")

product_repository = Repository[Product]()
supplier_repository = Repository[Supplier]()

product_repository.add(products[0])
product_repository.add(products[1])

supplier1 = Supplier("S101", "ABC Suppliers")
supplier2 = Supplier("S102", "XYZ Traders")

supplier_repository.add(supplier1)
supplier_repository.add(supplier2)

print("Products in repository:")
for product in product_repository.get_all():
    print(product)

print("\nSuppliers in repository:")
for supplier in supplier_repository.get_all():
    print(supplier)

print("\nFind product P101:")
print(product_repository.find_by_id("P101"))

print("\nFind supplier S102:")
print(supplier_repository.find_by_id("S102"))


# --------------------------------------------------
# TASK 5: Integer caching and is vs ==
# --------------------------------------------------

print("\nTASK 5: INTEGER CACHING")

a = 100
b = 100

print("a == b:", a == b)
print("a is b:", a is b)

x = 1000
y = 1000

print("x == y:", x == y)
print("x is y:", x is y)

print("\nCorrect way to compare values:")
print("Use == to compare values.")
print("Use is to compare object identity.")
