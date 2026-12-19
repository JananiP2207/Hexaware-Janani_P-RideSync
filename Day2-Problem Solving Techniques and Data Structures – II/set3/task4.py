# Task 4: Highest Average Parcel Count in a 4-Hour Window

hourly_parcels = [
    120, 150, 180, 200,
    250, 300, 350, 400,
    380, 360, 320, 280,
    220, 190, 170, 160,
    140, 130, 150, 180,
    210, 230, 250, 270
]

window_size = 4

# Calculate first four-hour window
current_sum = sum(hourly_parcels[:window_size])

max_sum = current_sum
best_start = 0

# Slide the window
for i in range(window_size, len(hourly_parcels)):

    current_sum += hourly_parcels[i]
    current_sum -= hourly_parcels[i - window_size]

    if current_sum > max_sum:
        max_sum = current_sum
        best_start = i - window_size + 1

best_average = max_sum / window_size

print("HOURLY PARCEL COUNTS:")
print(hourly_parcels)

print("\nHIGHEST AVERAGE 4-HOUR WINDOW")
print("Starting Hour:", best_start)
print("Ending Hour:", best_start + window_size - 1)
print("Total Parcels:", max_sum)
print("Average Parcels per Hour:", round(best_average, 2))
