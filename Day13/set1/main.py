
from typing import Protocol, NamedTuple
from dataclasses import dataclass
import sys


# ==================================================
print("TASK 1: CUSTOMER CLASS WITH DUNDER METHODS")
# ==================================================

class Customer:

    def __init__(self, name, email, phone):
        self.name = name
        self.email = email.strip().lower()
        self.phone = phone

    def __eq__(self, other):
        if not isinstance(other, Customer):
            return NotImplemented
        return self.email == other.email

    def __hash__(self):
        return hash(self.email)

    def __repr__(self):
        return f"Customer(name={self.name!r}, email={self.email!r})"

    def __str__(self):
        return f"{self.name} ({self.email})"


print("========== CUSTOMER DE-DUPLICATION ==========")

customers = [
    Customer("Asha", "ASHA@gmail.com", "9876543210"),
    Customer("Bala", "bala@gmail.com", "9876543211"),
    Customer("Asha Kumar", "asha@gmail.com ", "9876543212"),
    Customer("Charan", "charan@gmail.com", "9876543213")
]

unique_customers = set(customers)

print("Original customer count:", len(customers))
print("Unique customer count:", len(unique_customers))

for customer in unique_customers:
    print(customer)


# ==================================================
print("TASK 2: FROZEN DATACLASS AND NAMEDTUPLE")
# ==================================================

@dataclass(frozen=True)
class CustomerData:
    name: str
    email: str


class CustomerTuple(NamedTuple):
    name: str
    email: str


print("\n========== VALUE OBJECT COMPARISON ==========")

frozen_customer = CustomerData("Asha", "asha@gmail.com")
tuple_customer = CustomerTuple("Asha", "asha@gmail.com")

print("Frozen Dataclass:", frozen_customer)
print("NamedTuple:", tuple_customer)

print("Frozen Dataclass size:", sys.getsizeof(frozen_customer))
print("NamedTuple size:", sys.getsizeof(tuple_customer))

try:
    frozen_customer.name = "New Name"
except AttributeError as error:
    print("Frozen Dataclass Error:", error)

try:
    tuple_customer.name = "New Name"
except AttributeError as error:
    print("NamedTuple Error:", error)


# ==================================================
print("TASK 3: STRING CLEANING AND IMMUTABILITY")
# ==================================================

print("\n========== STRING CLEANING ==========")

full_name = "  ASHA KUMAR  "
email = " ASHA@GMAIL.COM "
phone = "9876543210"

clean_name = full_name.strip()
normalised_email = email.strip().lower()
name_parts = clean_name.split()

masked_phone = "*" * 6 + phone[-4:]

print("Original Name:", repr(full_name))
print("Cleaned Name:", clean_name)
print("First Name:", name_parts[0])
print("Last Name:", name_parts[1])
print("Normalised Email:", normalised_email)
print("Masked Phone:", masked_phone)

# Demonstrating string immutability
original = " hello "
cleaned = original.strip()

print("Original String:", repr(original))
print("New String:", repr(cleaned))
print("Original ID:", id(original))
print("Cleaned ID:", id(cleaned))

# Demonstrating string interning
a = sys.intern("customer")
b = sys.intern("customer")

print("Interned strings have same ID:", id(a) == id(b))


# ==================================================
print("TASK 4: PROTOCOL AND NOTIFIERS")
# ==================================================

class Notifier(Protocol):

    def send(self, message: str) -> None:
        ...


class EmailNotifier:

    def send(self, message: str) -> None:
        print("Email Notification:", message)


class SmsNotifier:

    def send(self, message: str) -> None:
        print("SMS Notification:", message)


print("\n========== NOTIFICATION SYSTEM ==========")

notifiers: list[Notifier] = [
    EmailNotifier(),
    SmsNotifier()
]

for notifier in notifiers:
    notifier.send("Welcome to our CRM system!")


# ==================================================
print("TASK 5: CLASSMETHOD AND STATICMETHOD")
# ==================================================

class CustomerRecord:

    def __init__(self, name, email, phone):
        self.name = name
        self.email = email.strip().lower()
        self.phone = phone

    @classmethod
    def from_csv_line(cls, csv_line):
        name, email, phone = csv_line.split(",")
        return cls(name.strip(), email.strip(), phone.strip())

    @staticmethod
    def validate_email(email):
        return "@" in email and "." in email.split("@")[-1]


print("\n========== CUSTOMER RECORD CREATION ==========")

record = CustomerRecord.from_csv_line(
    "Ravi, RAVI@GMAIL.COM, 9876543210"
)

print("Name:", record.name)
print("Email:", record.email)
print("Phone:", record.phone)

print(
    "Email Valid:",
    CustomerRecord.validate_email(record.email)
)
