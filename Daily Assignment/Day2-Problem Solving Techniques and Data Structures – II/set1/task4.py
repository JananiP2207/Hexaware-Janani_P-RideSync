# Task 4: Find Busiest 3-Hour Window

import random

# Generate request counts for 24 hours (1440 minutes)
random.seed(10)
requests = [random.randint(100, 1000) for _ in range(1440)]

window_size = 180

# Calculate the first 3-hour window
current_sum = sum(requests[:window_size])
max_sum = current_sum

best_start = 0

# Slide the window minute by minute
for i in range(window_size, len(requests)):

    current_sum += requests[i]
    current_sum -= requests[i - window_size]

    if current_sum > max_sum:
        max_sum = current_sum
        best_start = i - window_size + 1

# Convert starting minute into hours and minutes
start_hour = best_start // 60
start_minute = best_start % 60

end_minute = best_start + window_size
end_hour = end_minute // 60
end_minute = end_minute % 60

print("TOTAL RECORDS:", len(requests))
print("WINDOW SIZE:", window_size, "minutes")

print("\nBUSIEST 3-HOUR WINDOW")
print("Start Time: {:02d}:{:02d}".format(start_hour, start_minute))
print("End Time: {:02d}:{:02d}".format(end_hour, end_minute))
print("Total Requests:", max_sum)
print("Average Requests per Minute:", round(max_sum / window_size, 2))
