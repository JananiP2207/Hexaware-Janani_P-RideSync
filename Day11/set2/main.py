# Utility Billing Calculator

# Get customer details
print("--------------------------------")
print("task1")
print("--------------------------------")
customer_name: str = "Arun"
units: float = 250.0

# Calculate electricity bill

if units < 0:
    bill: float = 0.0
    print("Invalid electricity reading")

elif units <= 100:
    bill = units * 2

elif units <= 200:
    bill = (100 * 2) + ((units - 100) * 3)

elif units <= 400:
    bill = (100 * 2) + (100 * 3) + ((units - 200) * 5)

else:
    bill = (100 * 2) + (100 * 3) + (200 * 5) + ((units - 400) * 7)

if units >= 0:
    print(f"Customer Name: {customer_name}")
    print(f"Units Consumed: {units:.2f}")
    print(f"Electricity Charge: Rs.{bill:.2f}")

print("--------------------------------")
print("task2")
print("--------------------------------")
# Consumer category

category: str = "domestic"

match category.lower():

    case "domestic":
        fixed_charge: float = 50.0

    case "commercial":
        fixed_charge = 150.0

    case "industrial":
        fixed_charge = 300.0

    case _:
        fixed_charge = 0.0
        print("Invalid consumer category")

print(f"Consumer Category: {category}")
print(f"Fixed Charge: Rs.{fixed_charge:.2f}")

print("--------------------------------")
print("task3")
print("--------------------------------")
# Payment details

late_payment: bool = False
online_payment: bool = True

surcharge: float = 0.0
rebate: float = 0.0

if late_payment:
    surcharge = bill * 0.05

if online_payment:
    rebate = bill * 0.02

# Operator precedence:
# Multiplication is performed before addition and subtraction.

total_bill: float = bill + fixed_charge + surcharge - rebate

print(f"Late Payment Surcharge: Rs.{surcharge:.2f}")
print(f"Online Payment Rebate: Rs.{rebate:.2f}")
print(f"Total Electricity Bill: Rs.{total_bill:.2f}")

print("--------------------------------")
print("task4")
print("--------------------------------")
# 12-month electricity consumption statement

monthly_consumption: list[int] = [
    120, 150, 180, 200,
    220, 250, 190, 160,
    140, 210, 230, 270
]

print("\n========== 12 MONTH CONSUMPTION STATEMENT ==========")

total_units: int = 0

for month in range(12):

    units: int = monthly_consumption[month]

    total_units += units

    print(f"Month {month + 1:<3} : {units:>5} units")

print("-" * 45)

print(f"Total Consumption: {total_units} units")
print(f"Average Consumption: {total_units / 12:.2f} units")

# Formatted Electricity Bill

print("\n")
print("=" * 45)
print(f"{'ELECTRICITY BILL':^45}")
print("=" * 45)

print(f"{'Customer Name':<25}: {customer_name}")
print(f"{'Consumer Category':<25}: {category}")
print(f"{'Units Consumed':<25}: {units:.2f}")

print("-" * 45)

print(f"{'Electricity Charge':<25}: Rs.{bill:>10.2f}")
print(f"{'Fixed Charge':<25}: Rs.{fixed_charge:>10.2f}")
print(f"{'Late Surcharge':<25}: Rs.{surcharge:>10.2f}")
print(f"{'Online Rebate':<25}: Rs.{rebate:>10.2f}")

print("-" * 45)

print(f"{'TOTAL BILL':<25}: Rs.{total_bill:>10.2f}")

print("=" * 45)

# Accept meter readings using while loop

print("\n========== METER READING INPUT ==========")

while True:

    reading: str = input(
        "Enter electricity units (or q to quit): "
    )

    if reading.lower() == "q":
        print("Meter reading entry stopped.")
        break

    try:
        units: float = float(reading)

        if units < 0:
            print("Invalid reading! Units cannot be negative.")
            continue

        print(f"Accepted Reading: {units:.2f} units")

    except ValueError:
        print("Invalid input! Please enter a numeric value.")
        continue

print("Thank you!")

# Boundary Testing

test_units: list[int] = [100, 101, 200, 201, 400, 401]

print("\n========== BOUNDARY TESTING ==========")

print(f"{'Units':<12} {'Expected Bill':<20}")
print("-" * 32)

for reading in test_units:

    if reading < 0:
        amount: float = 0.0

    elif reading <= 100:
        amount = reading * 2

    elif reading <= 200:
        amount = (100 * 2) + ((reading - 100) * 3)

    elif reading <= 400:
        amount = (100 * 2) + (100 * 3) + ((reading - 200) * 5)

    else:
        amount = (100 * 2) + (100 * 3) + (200 * 5) + ((reading - 400) * 7)

    print(f"{reading:<12} Rs.{amount:<17.2f}")
