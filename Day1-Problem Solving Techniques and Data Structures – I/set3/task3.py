#Double-Booked Appointment Detection

# Sample hospital appointment records

appointments = [
    {
        "appointmentId": 101,
        "patientId": "P101",
        "doctorId": "D01",
        "date": "2026-12-20",
        "time": "09:00"
    },
    {
        "appointmentId": 102,
        "patientId": "P102",
        "doctorId": "D01",
        "date": "2026-12-20",
        "time": "09:00"
    },
    {
        "appointmentId": 103,
        "patientId": "P103",
        "doctorId": "D02",
        "date": "2026-12-20",
        "time": "09:00"
    },
    {
        "appointmentId": 104,
        "patientId": "P104",
        "doctorId": "D01",
        "date": "2026-12-20",
        "time": "10:00"
    },
    {
        "appointmentId": 105,
        "patientId": "P105",
        "doctorId": "D02",
        "date": "2026-12-20",
        "time": "09:00"
    },
    {
        "appointmentId": 106,
        "patientId": "P106",
        "doctorId": "D01",
        "date": "2026-12-20",
        "time": "10:00"
    }
]


def detect_double_bookings(appointments):
    booked_slots = {}
    duplicates = []

    for appointment in appointments:

        # Unique slot based on doctor, date and time
        key = (
            appointment["doctorId"],
            appointment["date"],
            appointment["time"]
        )

        if key in booked_slots:
            duplicates.append(
                (booked_slots[key], appointment)
            )
        else:
            booked_slots[key] = appointment

    return duplicates


# Detect duplicate bookings
duplicates = detect_double_bookings(appointments)

print("TOTAL APPOINTMENTS:", len(appointments))

print("\nDOUBLE-BOOKED APPOINTMENTS:")

if duplicates:
    for first, second in duplicates:
        print("\nExisting Appointment:", first["appointmentId"])
        print("Conflicting Appointment:", second["appointmentId"])
        print("Doctor ID:", second["doctorId"])
        print("Patient ID:", second["patientId"])
        print("Date:", second["date"])
        print("Time:", second["time"])
else:
    print("No double bookings found.")

print("\nTOTAL CONFLICTS:", len(duplicates))
