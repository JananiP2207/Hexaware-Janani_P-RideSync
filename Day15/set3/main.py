
from datetime import date, datetime, timedelta, timezone
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError
from typing import Optional


# ==================================================
# INVOICE CLASS
# ==================================================

class Invoice:
    def __init__(self, invoice_id, customer, invoice_date, amount):
        self.invoice_id = invoice_id
        self.customer = customer
        self.invoice_date = invoice_date
        self.amount = amount
        self.due_date = invoice_date + timedelta(days=30)

    def __repr__(self):
        return (
            f"Invoice({self.invoice_id}, "
            f"Due={self.due_date}, Amount={self.amount})"
        )


# ==================================================
# TASK 1: DUE DATE AND OVERDUE DAYS
# ==================================================

print("\nTASK 1: DUE DATE AND OVERDUE DAYS")

AS_OF_DATE = date(2027, 1, 2)

invoices = [
    Invoice("INV101", "Asha", date(2026, 11, 20), 45000),
    Invoice("INV102", "Bala", date(2026, 12, 1), 90000),
    Invoice("INV103", "Charan", date(2026, 12, 3), 30000),
    Invoice("INV104", "Divya", date(2026, 11, 1), 80000),
    Invoice("INV105", "Esha", date(2026, 12, 5), 25000)
]


def calculate_overdue_days(invoice, reference_date):
    return max((reference_date - invoice.due_date).days, 0)


for invoice in invoices:
    overdue = calculate_overdue_days(invoice, AS_OF_DATE)

    print(
        invoice.invoice_id,
        "| Invoice date:", invoice.invoice_date,
        "| Due date:", invoice.due_date,
        "| Overdue days:", overdue
    )


# ==================================================
# TASK 2: TIME-ZONE CONVERSION USING zoneinfo
# ==================================================

print("\nTASK 2: TIME-ZONE CONVERSION")


def get_timezone(zone_name):
    try:
        return ZoneInfo(zone_name)
    except ZoneInfoNotFoundError:
        raise RuntimeError(
            "Time-zone database is missing. "
            "Run: py -m pip install tzdata"
        )


utc_zone = get_timezone("UTC")
india_zone = get_timezone("Asia/Kolkata")
new_york_zone = get_timezone("America/New_York")


utc_timestamps = [
    datetime(2027, 1, 2, 12, 0, tzinfo=utc_zone),
    datetime(2027, 1, 2, 0, 0, tzinfo=utc_zone),
    datetime(2027, 7, 1, 12, 0, tzinfo=utc_zone),
    datetime(2027, 3, 14, 7, 0, tzinfo=utc_zone),
    datetime(2026, 12, 31, 23, 0, tzinfo=utc_zone)
]


for timestamp in utc_timestamps:
    india_time = timestamp.astimezone(india_zone)
    new_york_time = timestamp.astimezone(new_york_zone)

    print("\nUTC:", timestamp.strftime("%Y-%m-%d %H:%M %Z"))
    print("India:", india_time.strftime("%Y-%m-%d %H:%M %Z"))
    print("New York:", new_york_time.strftime("%Y-%m-%d %H:%M %Z"))


# Naive versus aware datetime

naive_datetime = datetime(2027, 1, 2, 12, 0)

aware_datetime = datetime(
    2027, 1, 2, 12, 0,
    tzinfo=timezone.utc
)

print("\nNaive datetime:", naive_datetime)
print("Aware datetime:", aware_datetime)
print("Naive timezone:", naive_datetime.tzinfo)
print("Aware timezone:", aware_datetime.tzinfo)


# ==================================================
# TASK 3: NEXT WORKING DAY
# ==================================================

print("\nTASK 3: NEXT WORKING DAY")

holidays = {
    date(2027, 1, 1),
    date(2027, 1, 4)
}


def next_working_day(start_date, holiday_list):
    candidate = start_date + timedelta(days=1)

    while candidate.weekday() >= 5 or candidate in holiday_list:
        candidate += timedelta(days=1)

    return candidate


test_dates = [
    date(2026, 12, 31),
    date(2027, 1, 1),
    date(2027, 1, 2),
    date(2027, 1, 3),
    date(2027, 1, 5)
]


for start in test_dates:
    result = next_working_day(start, holidays)

    print(
        "Starting:", start,
        "-> Next working day:", result
    )


# ==================================================
# TASK 4: OPTIONAL / UNION TYPE AND GUARD CLAUSE
# ==================================================

print("\nTASK 4: NONE HANDLING")


def find_invoice(
    invoice_list, invoice_id
) -> Optional[Invoice]:

    for invoice in invoice_list:
        if invoice.invoice_id == invoice_id:
            return invoice

    return None


def display_invoice(invoice):

    if invoice is None:
        print("Invoice not found")
        return

    print(
        "Invoice found:",
        invoice.invoice_id,
        "| Customer:", invoice.customer,
        "| Amount:", invoice.amount
    )


found_invoice = find_invoice(invoices, "INV101")
display_invoice(found_invoice)

missing_invoice = find_invoice(invoices, "INV999")
display_invoice(missing_invoice)


# ==================================================
# TASK 5: SORT OVERDUE INVOICES
# ==================================================

print("\nTASK 5: SORTED OVERDUE INVOICES")


overdue_invoices = list(
    filter(
        lambda invoice: calculate_overdue_days(
            invoice, AS_OF_DATE
        ) > 0,
        invoices
    )
)


sorted_overdue = sorted(
    overdue_invoices,
    key=lambda invoice: (
        -calculate_overdue_days(invoice, AS_OF_DATE),
        -invoice.amount
    )
)


for invoice in sorted_overdue:
    print(
        invoice.invoice_id,
        "| Overdue days:",
        calculate_overdue_days(invoice, AS_OF_DATE),
        "| Amount:",
        invoice.amount
    )


# ==================================================
# ADDITIONAL BOUNDARY TESTS
# ==================================================

print("\nBOUNDARY TESTS")


due_today = Invoice(
    "TEST01", "Test A", date(2026, 12, 3), 1000
)

due_tomorrow = Invoice(
    "TEST02", "Test B", date(2026, 12, 4), 1000
)

due_yesterday = Invoice(
    "TEST03", "Test C", date(2026, 12, 2), 1000
)


for invoice in [due_today, due_tomorrow, due_yesterday]:
    print(
        invoice.invoice_id,
        "| Due:", invoice.due_date,
        "| Overdue:",
        calculate_overdue_days(invoice, AS_OF_DATE)
    )


print("\nAll date and invoice tests completed successfully.")
