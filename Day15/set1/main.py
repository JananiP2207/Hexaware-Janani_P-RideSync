
from functools import reduce, partial
from datetime import date


# ==================================================
# ORDER CLASS
# ==================================================

class Order:
    def __init__(
        self, order_id, amount, pincode, stock_available,
        coupon_expiry, payment_mode
    ):
        self.order_id = order_id
        self.amount = amount
        self.pincode = pincode
        self.stock_available = stock_available
        self.coupon_expiry = coupon_expiry
        self.payment_mode = payment_mode

    def __repr__(self):
        return f"Order({self.order_id}, Amount={self.amount})"


# ==================================================
# TASK 1: FIVE REUSABLE VALIDATION RULES
# ==================================================

allowed_payment_modes = {"UPI", "CARD", "COD"}
valid_pincodes = {"600001", "600002", "600003", "600004", "600005"}

def valid_amount(order):
    return order.amount > 0

def valid_pincode(order):
    return (
        len(order.pincode) == 6
        and order.pincode.isdigit()
        and order.pincode in valid_pincodes
    )

def stock_available(order):
    return order.stock_available

def coupon_not_expired(order):
    return order.coupon_expiry >= date.today()

def payment_allowed(order):
    return order.payment_mode in allowed_payment_modes


# ==================================================
# TASK 2: COMBINE RULES USING and_, or_ AND negate
# ==================================================

def and_(*rules):
    return lambda order: all(rule(order) for rule in rules)

def or_(*rules):
    return lambda order: any(rule(order) for rule in rules)

def negate(rule):
    return lambda order: not rule(order)


validate_order = and_(
    valid_amount,
    valid_pincode,
    stock_available,
    coupon_not_expired,
    payment_allowed
)


# ==================================================
# SAMPLE DATA: 10 ORDERS
# ==================================================

orders = [
    Order("O101", 1500, "600001", True, date(2027, 12, 31), "UPI"),
    Order("O102", 2500, "600002", True, date(2026, 1, 1), "CARD"),
    Order("O103", -500, "600003", True, date(2027, 12, 31), "COD"),
    Order("O104", 3000, "123", True, date(2027, 12, 31), "UPI"),
    Order("O105", 1200, "600004", False, date(2027, 12, 31), "CARD"),
    Order("O106", 4500, "600005", True, date(2027, 12, 31), "CASH"),
    Order("O107", 800, "600001", True, date(2027, 12, 31), "COD"),
    Order("O108", 2200, "600002", True, date(2027, 12, 31), "UPI"),
    Order("O109", 1800, "600003", True, date(2025, 12, 31), "CARD"),
    Order("O110", 5000, "600004", True, date(2027, 12, 31), "CARD")
]


print("\nTASK 1: VALIDATION RULES")
for order in orders:
    print(order.order_id, validate_order(order))


print("\nTASK 2: FILTER VALID ORDERS")

valid_orders = list(filter(validate_order, orders))
print("Valid orders:", valid_orders)

# OR example: an order has either a valid amount or available stock
amount_or_stock = or_(valid_amount, stock_available)
print(
    "Orders with valid amount OR stock:",
    [o.order_id for o in filter(amount_or_stock, orders)]
)

# NOT example: orders with expired coupons
expired_coupon = negate(coupon_not_expired)
print(
    "Expired coupon orders:",
    [o.order_id for o in filter(expired_coupon, orders)]
)


# ==================================================
# TASK 3: map() AND reduce()
# ==================================================


print("\nTASK 3: TOTAL PAYABLE AND HIGHEST ORDER VALUE")

order_amounts = list(map(lambda order: order.amount, valid_orders))

total_payable = reduce(lambda a, b: a + b, order_amounts, 0)

highest_order = reduce(
    lambda a, b: a if a.amount > b.amount else b,
    valid_orders
)

print("Order amounts:", order_amounts)
print("Total payable:", total_payable)
print("Highest order:", highest_order)


# ==================================================
# TASK 4: functools.partial TAX CALCULATORS
# ==================================================

def calculate_tax(amount, tax_rate):
    return amount * tax_rate

karnataka_tax = partial(calculate_tax, tax_rate=0.18)
tamil_nadu_tax = partial(calculate_tax, tax_rate=0.12)
kerala_tax = partial(calculate_tax, tax_rate=0.15)

sample_amount = 10000

print("\nTASK 4: STATE TAX CALCULATORS")
print("Karnataka tax:", karnataka_tax(sample_amount))
print("Tamil Nadu tax:", tamil_nadu_tax(sample_amount))
print("Kerala tax:", kerala_tax(sample_amount))


# ==================================================
# TASK 5: NONE HANDLING
# ==================================================

def find_order_by_id(order_list, order_id) -> Order | None:
    for order in order_list:
        if order.order_id == order_id:
            return order

    return None


print("\nTASK 5: NONE HANDLING")

# Before: unsafe handling
def old_find_order(order_list, order_id):
    for order in order_list:
        if order.order_id == order_id:
            return order
    # No explicit return: Python silently returns None


# After: explicit Optional result and guard clause
def get_order_summary(order):
    if order is None:
        return "Order not found"

    return f"{order.order_id}: Amount {order.amount}"


# Walrus operator: assign and check in one expression
if (found_order := find_order_by_id(orders, "O101")) is not None:
    print("Found:", get_order_summary(found_order))

if (missing_order := find_order_by_id(orders, "O999")) is not None:
    print(get_order_summary(missing_order))
else:
    print("O999 was not found")

print("\nBefore: missing order silently returned None")
print("After: missing order is explicitly checked before use")
