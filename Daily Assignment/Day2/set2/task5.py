# Task 5: Merge Two Sorted Regional Claim Lists

def merge_claims(region_a, region_b):

    i = 0
    j = 0

    merged = []

    # Compare elements from both lists
    while i < len(region_a) and j < len(region_b):

        if region_a[i] <= region_b[j]:
            merged.append(region_a[i])
            i += 1
        else:
            merged.append(region_b[j])
            j += 1

    # Add remaining elements from Region A
    while i < len(region_a):
        merged.append(region_a[i])
        i += 1

    # Add remaining elements from Region B
    while j < len(region_b):
        merged.append(region_b[j])
        j += 1

    return merged


# Regional claim lists
region_a = [101, 105, 110, 120, 135, 150]
region_b = [102, 106, 115, 125, 130, 145]

print("REGION A CLAIMS:", region_a)
print("REGION B CLAIMS:", region_b)

merged_claims = merge_claims(region_a, region_b)

print("\nMERGED CLAIM LIST:")
print(merged_claims)


# Test with duplicate IDs
print("\nDUPLICATE VALUE TEST")

region_a = [10, 20, 30]
region_b = [20, 25, 35]

print("Merged:", merge_claims(region_a, region_b))


# Test with empty lists
print("\nEMPTY INPUT TEST")

print("Both empty:", merge_claims([], []))
print("Region A empty:", merge_claims([], [10, 20, 30]))
print("Region B empty:", merge_claims([5, 15, 25], []))
