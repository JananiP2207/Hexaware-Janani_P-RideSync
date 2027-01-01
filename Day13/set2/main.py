
import time
import io
from typing import Final, Protocol


# ==================================================
# TASK 1: BUILD INVOICE USING +=, join() AND StringIO
# ==================================================

print("\n========== INVOICE GENERATION TIMING ==========")

# Generate 1000 invoice line items
items = []

for i in range(1, 1001):
    items.append(f"Product {i} - Rs. 100.00\n")


# Method 1: Using +=
start_time = time.perf_counter()

invoice_text = ""

for item in items:
    invoice_text += item

plus_time = time.perf_counter() - start_time


# Method 2: Using join()
start_time = time.perf_counter()

invoice_join = "".join(items)

join_time = time.perf_counter() - start_time


# Method 3: Using StringIO
start_time = time.perf_counter()

buffer = io.StringIO()

for item in items:
    buffer.write(item)

invoice_stringio = buffer.getvalue()

stringio_time = time.perf_counter() - start_time


print(f"Using +=       : {plus_time:.6f} seconds")
print(f"Using join()   : {join_time:.6f} seconds")
print(f"Using StringIO : {stringio_time:.6f} seconds")


# ==================================================
# TASK 2: FORMAT INVOICE USING F-STRINGS
# ==================================================

print("\n========== FORMATTED INVOICE ==========")

invoice_template = """
                 ABC COMPANY
              CUSTOMER INVOICE
------------------------------------------------------------
Product              Quantity       Price          Total
------------------------------------------------------------
"""

line_items = [
    ("Laptop", 2, 45000),
    ("Keyboard", 3, 1500),
    ("Mouse", 5, 800),
    ("Monitor", 2, 12000)
]

subtotal = 0

print(invoice_template)

for product, quantity, price in line_items:

    total = quantity * price
    subtotal += total

    print(
        f"{product.ljust(20)}"
        f"{str(quantity).rjust(8)}"
        f"{('Rs. ' + format(price, ',.2f')).rjust(15)}"
        f"{('Rs. ' + format(total, ',.2f')).rjust(18)}"
    )

tax_rate = 0.18
tax_amount = subtotal * tax_rate
grand_total = subtotal + tax_amount

print("------------------------------------------------------------")
print(f"{'Subtotal:'.rjust(40)} Rs. {subtotal:,.2f}")
print(f"{'Tax (18%):'.rjust(40)} Rs. {tax_amount:,.2f}")
print(f"{'Grand Total:'.rjust(40)} Rs. {grand_total:,.2f}")


# ==================================================
# TASK 3: InvoiceLine AND Invoice DUNDER METHODS
# ==================================================

class InvoiceLine:

    def __init__(self, product, quantity, price):
        self.product = product
        self.quantity = quantity
        self.price = price

    def __str__(self):
        return (
            f"{self.product} - "
            f"Quantity: {self.quantity}, "
            f"Price: Rs. {self.price:,.2f}"
        )

    def __repr__(self):
        return (
            f"InvoiceLine({self.product!r}, "
            f"{self.quantity!r}, {self.price!r})"
        )


class Invoice:

    def __init__(self, invoice_number, customer_name, lines):
        self.invoice_number = invoice_number
        self.customer_name = customer_name
        self.lines = lines

    def calculate_total(self):
        return sum(
            line.quantity * line.price
            for line in self.lines
        )

    def __str__(self):
        return (
            f"Invoice {self.invoice_number} "
            f"for {self.customer_name}"
        )

    def __repr__(self):
        return (
            f"Invoice({self.invoice_number!r}, "
            f"{self.customer_name!r}, {self.lines!r})"
        )


print("\n========== DUNDER METHOD DEMONSTRATION ==========")

invoice_lines = [
    InvoiceLine("Laptop", 2, 45000),
    InvoiceLine("Keyboard", 3, 1500)
]

invoice = Invoice("INV101", "Arun", invoice_lines)

print("Using str():", str(invoice))
print("Using repr():", repr(invoice))

print("\nInvoice Line:")
print(str(invoice_lines[0]))
print(repr(invoice_lines[0]))


# ==================================================
# TASK 4: typing.Final TAX RATE CONSTANT
# ==================================================

print("\n========== FINAL TAX RATE ==========")

TAX_RATE: Final[float] = 0.18

print(f"Tax Rate: {TAX_RATE:.0%}")

# TAX_RATE = 0.20
# Uncomment the above line to demonstrate reassignment.
# A static type checker should report an error because
# a Final variable cannot be reassigned.


# ==================================================
# TASK 5: PRINTABLE PROTOCOL
# ==================================================

class Printable(Protocol):

    def print_content(self) -> None:
        ...


class InvoiceDocument:

    def print_content(self):
        print("Printing invoice document...")


class ReportDocument:

    def print_content(self):
        print("Printing financial report...")


print("\n========== PRINTABLE PROTOCOL ==========")

documents: list[Printable] = [
    InvoiceDocument(),
    ReportDocument()
]

for document in documents:
    document.print_content()
