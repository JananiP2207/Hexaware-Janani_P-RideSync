
from itertools import groupby, chain, islice
from collections import defaultdict, Counter
from functools import reduce
from pathlib import Path
import json


# ==================================================
# TASK 1: CREATE SAMPLE SERVER LOG FILE
# ==================================================

LOG_FILE = Path("server.log")

services = ["Auth", "Payment", "Inventory", "Order"]

statuses = [
    "INFO", "ERROR", "INFO", "ERROR",
    "WARNING", "ERROR", "INFO", "ERROR"
]

with LOG_FILE.open("w", encoding="utf-8") as file:

    for i in range(1, 101):

        hour = 9 + (i % 4)
        minute = i % 60

        service = services[(i - 1) % len(services)]
        status = statuses[(i - 1) % len(statuses)]
        response_time = 100 + (i * 15) % 500

        log = {
            "timestamp": f"2027-01-02 {hour:02d}:{minute:02d}:00",
            "service": service,
            "level": status,
            "response_time": response_time
        }

        file.write(json.dumps(log) + "\n")

        # Insert malformed records
        if i == 25:
            file.write("This is a malformed log line\n")

        if i == 60:
            file.write('{"timestamp": "invalid", "service": "Test"}\n')

print("Sample server log created.")


# ==================================================
# TASK 2: GENERATOR TO READ LOG FILE LAZILY
# ==================================================

def read_logs(filename):

    with open(filename, "r", encoding="utf-8") as file:

        for line_number, line in enumerate(file, start=1):

            try:
                record = json.loads(line)

                required_fields = [
                    "timestamp",
                    "service",
                    "level",
                    "response_time"
                ]

                for field in required_fields:
                    if field not in record:
                        raise KeyError(field)

                # Validate timestamp format
                from datetime import datetime

                timestamp = datetime.strptime(
                    record["timestamp"],
                    "%Y-%m-%d %H:%M:%S"
                )

                if not isinstance(record["response_time"], (int, float)):
                    raise ValueError("Invalid response time")

                record["hour"] = timestamp.strftime("%Y-%m-%d %H")

                yield record

            except (json.JSONDecodeError, KeyError, ValueError) as error:
                print(
                    f"Malformed line {line_number}: {error}"
                )


# ==================================================
# LOAD VALID RECORDS
# ==================================================

records = list(read_logs(LOG_FILE))

print("\nTASK 1: LOG READING SUMMARY")
print("Valid log records:", len(records))


# ==================================================
# TASK 3: GROUP ERROR COUNTS PER HOUR
# ==================================================

print("\nTASK 2: ERROR COUNTS PER HOUR")

error_records = [
    record for record in records
    if record["level"] == "ERROR"
]

# groupby requires sorted data
sorted_errors = sorted(
    error_records,
    key=lambda record: record["hour"]
)

for hour, group in groupby(
    sorted_errors,
    key=lambda record: record["hour"]
):
    count = sum(1 for record in group)

    print(hour, ":", count, "errors")


# ==================================================
# TASK 4: chain() AND islice()
# ==================================================

print("\nTASK 3: FIRST 10 ERRORS")

# chain combines two iterables
first_half = error_records[:len(error_records) // 2]
second_half = error_records[len(error_records) // 2:]

combined_errors = chain(first_half, second_half)

first_ten_errors = list(islice(combined_errors, 10))

for error in first_ten_errors:
    print(
        error["timestamp"],
        "|",
        error["service"],
        "|",
        error["level"]
    )


# ==================================================
# TASK 5: GROUP ERRORS BY SERVICE
# ==================================================

print("\nTASK 4: ERRORS BY SERVICE")

errors_by_service = defaultdict(list)

for record in error_records:
    errors_by_service[record["service"]].append(record)

for service, errors in errors_by_service.items():
    print(service, ":", len(errors), "errors")


# ==================================================
# TASK 6: AVERAGE RESPONSE TIME
# ==================================================

print("\nTASK 5: AVERAGE RESPONSE TIME PER SERVICE")

response_times = defaultdict(list)

for record in records:
    response_times[record["service"]].append(
        record["response_time"]
    )

average_response_time = {
    service: sum(times) / len(times)
    for service, times in response_times.items()
}

for service, average in average_response_time.items():
    print(service, ":", round(average, 2), "ms")


# ==================================================
# TASK 7: REDUCE() VS BUILT-IN max()
# ==================================================

print("\nTASK 6: MAXIMUM RESPONSE TIME")

maximum_reduce = reduce(
    lambda a, b: a if a > b else b,
    (record["response_time"] for record in records)
)

maximum_builtin = max(
    record["response_time"]
    for record in records
)

print("Using reduce():", maximum_reduce, "ms")
print("Using max():", maximum_builtin, "ms")

assert maximum_reduce == maximum_builtin


# ==================================================
# TASK 8: COMPREHENSION VS EXPLICIT LOOP
# ==================================================

print("\nTASK 7: COMPREHENSION VS LOOP")

# Comprehension version
comprehension_errors = [
    record for record in records
    if record["level"] == "ERROR"
]

# Explicit loop version
loop_errors = []

for record in records:
    if record["level"] == "ERROR":
        loop_errors.append(record)

print("Comprehension error count:", len(comprehension_errors))
print("Loop error count:", len(loop_errors))

assert comprehension_errors == loop_errors


# ==================================================
# TASK 9: 100,000 LINE PERFORMANCE COMPARISON
# ==================================================

print("\nTASK 8: PERFORMANCE AND MEMORY COMPARISON")

large_records = (
    {"level": "ERROR" if i % 5 == 0 else "INFO"}
    for i in range(100000)
)

# Create a list for both approaches
large_data = list(large_records)

# Comprehension
comprehension_result = [
    record for record in large_data
    if record["level"] == "ERROR"
]

# Explicit loop
loop_result = []

for record in large_data:
    if record["level"] == "ERROR":
        loop_result.append(record)

print("Total records:", len(large_data))
print("Comprehension result:", len(comprehension_result))
print("Loop result:", len(loop_result))

assert comprehension_result == loop_result

print("\nAll server log analytics completed successfully.")
