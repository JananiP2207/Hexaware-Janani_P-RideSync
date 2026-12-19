#dp- maximum appointments

# Hospital appointment scheduling

appointments = [
    {"id": 1, "start": 9, "end": 10},
    {"id": 2, "start": 9, "end": 11},
    {"id": 3, "start": 10, "end": 12},
    {"id": 4, "start": 11, "end": 12},
    {"id": 5, "start": 12, "end": 13},
    {"id": 6, "start": 12, "end": 14},
    {"id": 7, "start": 13, "end": 14},
    {"id": 8, "start": 14, "end": 15}
]


# --------------------------------
# GREEDY APPROACH
# --------------------------------

def greedy_schedule(appointments):

    # Sort by finishing time
    sorted_appointments = sorted(
        appointments,
        key=lambda x: x["end"]
    )

    selected = []
    last_end = -1

    for appointment in sorted_appointments:

        if appointment["start"] >= last_end:
            selected.append(appointment)
            last_end = appointment["end"]

    return selected


# --------------------------------
# DYNAMIC PROGRAMMING APPROACH
# --------------------------------

def dp_schedule(appointments):

    # Sort appointments by finishing time
    arr = sorted(
        appointments,
        key=lambda x: x["end"]
    )

    n = len(arr)

    # Find previous non-overlapping appointment
    previous = []

    for i in range(n):
        prev_index = -1

        for j in range(i - 1, -1, -1):

            if arr[j]["end"] <= arr[i]["start"]:
                prev_index = j
                break

        previous.append(prev_index)

    # DP array
    dp = [0] * n

    for i in range(n):

        # Include current appointment
        include = 1

        if previous[i] != -1:
            include += dp[previous[i]]

        # Exclude current appointment
        exclude = dp[i - 1] if i > 0 else 0

        dp[i] = max(include, exclude)

    # Reconstruct selected appointments
    selected = []
    i = n - 1

    while i >= 0:

        include = 1

        if previous[i] != -1:
            include += dp[previous[i]]

        exclude = dp[i - 1] if i > 0 else 0

        if include > exclude:
            selected.append(arr[i])
            i = previous[i]
        else:
            i -= 1

    selected.reverse()

    return selected


# --------------------------------
# MAIN PROGRAM
# --------------------------------

greedy_result = greedy_schedule(appointments)
dp_result = dp_schedule(appointments)

print("TOTAL APPOINTMENTS:", len(appointments))

print("\nGREEDY APPROACH")
print("Maximum Appointments:", len(greedy_result))

for appointment in greedy_result:
    print(appointment)

print("\nDYNAMIC PROGRAMMING APPROACH")
print("Maximum Appointments:", len(dp_result))

for appointment in dp_result:
    print(appointment)

print("\nCOMPARISON")

if len(greedy_result) == len(dp_result):
    print("Both approaches found the maximum number of appointments.")
else:
    print("The results are different.")
