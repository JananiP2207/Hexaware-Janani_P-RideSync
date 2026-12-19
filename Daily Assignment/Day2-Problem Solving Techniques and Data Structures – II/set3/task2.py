# Task 2: Parcel Tracking using HashMap

# Parcel tracking information
parcels = {
    "TRK101": "Laptop",
    "TRK102": "Mobile",
    "TRK103": "Headphones",
    "TRK104": "Keyboard",
    "TRK105": "Monitor"
}

# Hub scanning records
scan_records = [
    ("TRK101", "Chennai"),
    ("TRK102", "Bangalore"),
    ("TRK101", "Chennai"),
    ("TRK103", "Hyderabad"),
    ("TRK104", "Chennai"),
    ("TRK102", "Bangalore"),
    ("TRK101", "Mumbai"),
    ("TRK105", "Delhi"),
    ("TRK103", "Hyderabad")
]

# Parcel lookup
print("PARCEL TRACKING LOOKUP")

search_id = "TRK101"

if search_id in parcels:
    print("Tracking ID:", search_id)
    print("Product:", parcels[search_id])
else:
    print("Parcel not found")


# Detect repeated scans at the same hub
print("\nREPEATED SCAN DETECTION")

scan_count = {}

for tracking_id, hub in scan_records:

    key = (tracking_id, hub)

    scan_count[key] = scan_count.get(key, 0) + 1

found = False

for key, count in scan_count.items():

    if count > 1:
        found = True

        print(
            "Tracking ID:", key[0],
            "| Hub:", key[1],
            "| Scanned:", count, "times"
        )

if not found:
    print("No repeated scans found.")


# Test missing parcel
print("\nMISSING PARCEL TEST")

print("TRK999:", parcels.get("TRK999", "Parcel not found"))
