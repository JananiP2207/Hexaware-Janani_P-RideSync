# Task 4: Longest Consecutive Days with More Than 100 Claims

from datetime import datetime, timedelta

# Daily claim records: date and number of claims
daily_claims = [
    ("2026-12-01", 120),
    ("2026-12-02", 135),
    ("2026-12-03", 110),
    ("2026-12-04", 90),
    ("2026-12-05", 150),
    ("2026-12-06", 160),
    ("2026-12-07", 125),
    ("2026-12-08", 140),
    ("2026-12-09", 80),
    ("2026-12-10", 115),
    ("2026-12-11", 130),
    ("2026-12-12", 145),
    ("2026-12-13", 95),
    ("2026-12-14", 105)
]

threshold = 100

current_start = None
current_length = 0

max_start = None
max_length = 0

previous_date = None

for date_text, claim_count in daily_claims:

    current_date = datetime.strptime(date_text, "%Y-%m-%d").date()

    # Check whether dates are consecutive
    consecutive_date = (
        previous_date is None or
        current_date == previous_date + timedelta(days=1)
    )

    if claim_count > threshold and consecutive_date:

        if current_length == 0:
            current_start = current_date

        current_length += 1

    elif claim_count > threshold:

        # A gap in dates starts a new run
        current_start = current_date
        current_length = 1

    else:
        current_length = 0
        current_start = None

    if current_length > max_length:
        max_length = current_length
        max_start = current_start

    previous_date = current_date

print("DAILY CLAIM RECORDS")

for date_text, claim_count in daily_claims:
    print(date_text, ":", claim_count, "claims")

print("\nLONGEST CONSECUTIVE RUN")
print("Threshold: More than", threshold, "claims per day")
print("Longest Run:", max_length, "days")

if max_length > 0:
    max_end = max_start + timedelta(days=max_length - 1)

    print("Start Date:", max_start)
    print("End Date:", max_end)
else:
    print("No qualifying days found.")
