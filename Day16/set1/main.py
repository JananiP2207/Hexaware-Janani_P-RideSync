
import csv
from collections import Counter, defaultdict
from contextlib import contextmanager
from pathlib import Path


# ==================================================
# TASK 1: CUSTOM EXCEPTION HIERARCHY
# ==================================================

class PaymentError(Exception):
    """Base exception for payment processing."""


class ValidationError(PaymentError):
    """Raised when payment data is invalid."""


class ReconciliationError(PaymentError):
    """Raised when payment reconciliation fails."""


class InvalidAmountError(ValidationError):
    """Raised when payment amount is invalid."""


# ==================================================
# CREATE SAMPLE CSV WITH 200 RECORDS
# ==================================================

CSV_FILE = Path("payments.csv")
AUDIT_FILE = Path("audit.log")

payment_modes = ["UPI", "CARD", "NETBANKING", "CASH"]

with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)

    writer.writerow([
        "payment_id",
        "customer",
        "amount",
        "payment_mode",
        "status"
    ])

    for i in range(1, 201):

        amount = str(500 + i * 10)

        # Deliberately insert invalid records
        if i == 10:
            amount = "invalid"

        elif i == 20:
            amount = "-500"

        elif i == 30:
            amount = "0"

        mode = payment_modes[(i - 1) % len(payment_modes)]

        row = [
            f"PAY{i:03d}",
            f"Customer{i}",
            amount,
            mode,
            "SUCCESS"
        ]

        # Missing amount field
        if i == 40:
            row = [f"PAY{i:03d}", f"Customer{i}", mode, "SUCCESS"]

        writer.writerow(row)

print("Sample CSV created with 200 payment rows.")


# ==================================================
# TASK 2: CONTEXT MANAGER FOR AUDIT LOG
# ==================================================

@contextmanager
def audit_logger(filename):

    log_file = open(filename, "w", encoding="utf-8")

    try:
        yield log_file
    finally:
        log_file.close()
        print("Audit log closed successfully.")


# ==================================================
# TASK 3: PROCESS PAYMENT RECORDS
# ==================================================

def validate_payment(row):

    try:
        payment_id = row["payment_id"]
        customer = row["customer"]
        raw_amount = row["amount"]
        payment_mode = row["payment_mode"]

    except KeyError as error:
        raise ValidationError(
            f"Missing required field: {error}"
        ) from error

    try:
        amount = float(raw_amount)

    except ValueError as error:
        raise InvalidAmountError(
            f"Invalid amount for {payment_id}: {raw_amount}"
        ) from error

    if amount <= 0:
        raise InvalidAmountError(
            f"Amount must be positive for {payment_id}"
        )

    if payment_mode not in payment_modes:
        raise ValidationError(
            f"Invalid payment mode for {payment_id}"
        )

    return {
        "payment_id": payment_id,
        "customer": customer,
        "amount": amount,
        "payment_mode": payment_mode
    }


# ==================================================
# TASK 4: REMOVE EXCEPTION ANTI-PATTERNS
# ==================================================

# Bad approach:
#
# try:
#     amount = float(value)
# except:
#     pass
#
# Problems:
# 1. Bare except catches unexpected errors.
# 2. pass silently hides the error.
#
# Correct approach:
#
# try:
#     amount = float(value)
# except ValueError as error:
#     print("Invalid amount:", error)
#
# This catches the expected error and reports it.


# ==================================================
# TASK 5: PROCESS CSV AND GENERATE ERROR REPORT
# ==================================================

print("\nPAYMENT FILE PROCESSING")

valid_payments = []
failure_types = Counter()
amount_by_mode = defaultdict(float)

total_rows = 0
successful_rows = 0

with audit_logger(AUDIT_FILE) as audit:

    with CSV_FILE.open("r", newline="", encoding="utf-8") as file:

        reader = csv.DictReader(file)

        for row in reader:

            total_rows += 1

            try:
                payment = validate_payment(row)

                valid_payments.append(payment)
                amount_by_mode[payment["payment_mode"]] += payment["amount"]

                successful_rows += 1

                audit.write(
                    f"SUCCESS: {payment['payment_id']}\n"
                )

            except InvalidAmountError as error:

                failure_types["InvalidAmountError"] += 1

                audit.write(f"ERROR: {error}\n")

            except ValidationError as error:

                failure_types["ValidationError"] += 1

                audit.write(f"ERROR: {error}\n")

            except PaymentError as error:

                failure_types["PaymentError"] += 1

                audit.write(f"ERROR: {error}\n")

            except (OSError, csv.Error) as error:

                failure_types[type(error).__name__] += 1

                audit.write(f"FILE ERROR: {error}\n")


# ==================================================
# DISPLAY RESULTS
# ==================================================

print("\nTASK 1: PROCESSING SUMMARY")

print("Total rows:", total_rows)
print("Successful payments:", successful_rows)
print("Failed payments:", sum(failure_types.values()))


print("\nTASK 2: FAILURE COUNT BY ERROR TYPE")

for error_type, count in failure_types.items():
    print(error_type, ":", count)


print("\nTASK 3: TOTAL AMOUNT PER PAYMENT MODE")

for mode, total in amount_by_mode.items():
    print(mode, ":", round(total, 2))


print("\nTASK 4: COMPREHENSIONS")

failed_payment_ids = [
    payment_id
    for payment_id in ["PAY010", "PAY020", "PAY030", "PAY040"]
]

successful_payment_ids = [
    payment["payment_id"]
    for payment in valid_payments
]

print("Failed test payment IDs:", failed_payment_ids)
print("Successful payment count:", len(successful_payment_ids))


print("\nTASK 5: ERROR SUMMARY REPORT")

error_summary = {
    error_type: count
    for error_type, count in failure_types.items()
}

print(error_summary)


# ==================================================
# FINAL VALIDATION
# ==================================================

assert total_rows == 200
assert successful_rows == 196
assert sum(failure_types.values()) == 4

print("\nAll payment processing tests completed.")
print("Output files created: payments.csv and audit.log")
