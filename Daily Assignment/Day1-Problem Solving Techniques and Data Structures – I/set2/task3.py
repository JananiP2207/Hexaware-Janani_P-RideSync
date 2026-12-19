#Duplicate Transaction Detection

from datetime import datetime

# Sample banking transactions
transactions = [
    {
        "transactionId": 101,
        "accountId": "ACC101",
        "amount": 5000,
        "merchant": "Amazon",
        "time": "2026-12-18 10:00:00"
    },
    {
        "transactionId": 102,
        "accountId": "ACC101",
        "amount": 5000,
        "merchant": "Amazon",
        "time": "2026-12-18 10:00:45"
    },
    {
        "transactionId": 103,
        "accountId": "ACC102",
        "amount": 3000,
        "merchant": "Flipkart",
        "time": "2026-12-18 10:05:00"
    },
    {
        "transactionId": 104,
        "accountId": "ACC101",
        "amount": 5000,
        "merchant": "Amazon",
        "time": "2026-12-18 10:02:00"
    },
    {
        "transactionId": 105,
        "accountId": "ACC103",
        "amount": 2000,
        "merchant": "Myntra",
        "time": "2026-12-18 10:10:00"
    },
    {
        "transactionId": 106,
        "accountId": "ACC102",
        "amount": 3000,
        "merchant": "Flipkart",
        "time": "2026-12-18 10:05:30"
    }
]


def detect_duplicates(transactions):
    seen = {}
    duplicates = []

    for transaction in transactions:
        key = (
            transaction["accountId"],
            transaction["amount"],
            transaction["merchant"]
        )

        current_time = datetime.strptime(
            transaction["time"], "%Y-%m-%d %H:%M:%S"
        )

        if key in seen:
            previous_time, previous_transaction = seen[key]

            time_difference = abs(
                (current_time - previous_time).total_seconds()
            )

            if time_difference <= 60:
                duplicates.append(
                    (previous_transaction, transaction)
                )

        # Keep the latest transaction for this account/amount/merchant
        if key not in seen or current_time > seen[key][0]:
            seen[key] = (current_time, transaction)

    return duplicates


# Detect duplicates
duplicate_transactions = detect_duplicates(transactions)

print("TOTAL TRANSACTIONS:", len(transactions))
print("\nDUPLICATE TRANSACTIONS:")

if duplicate_transactions:
    for first, second in duplicate_transactions:
        print("\nOriginal Transaction:", first["transactionId"])
        print("Duplicate Transaction:", second["transactionId"])
        print("Account ID:", second["accountId"])
        print("Amount:", second["amount"])
        print("Merchant:", second["merchant"])
else:
    print("No duplicates found.")

print("\nTOTAL DUPLICATE PAIRS:", len(duplicate_transactions))
