# Task 2: Duplicate and Near-Duplicate Claim Detection

class ClaimHashTable:

    def __init__(self):
        self.table = {}

    def normalize(self, policy_number, incident_date):
        policy = policy_number.strip().upper()
        date = incident_date.strip()
        return (policy, date)

    def add_claim(self, claim_id, policy_number, incident_date):

        key = self.normalize(policy_number, incident_date)

        if key in self.table:
            self.table[key].append(claim_id)
            return False

        self.table[key] = [claim_id]
        return True

    def display_duplicates(self):

        print("\nDUPLICATE CLAIMS:")

        found = False

        for key, claim_ids in self.table.items():

            if len(claim_ids) > 1:
                found = True

                print("Policy:", key[0])
                print("Incident Date:", key[1])
                print("Claim IDs:", claim_ids)

        if not found:
            print("No duplicates found.")


# Sample claims
claims = [
    (101, "POL123", "2026-12-01"),
    (102, " pol123 ", "2026-12-01"),
    (103, "POL456", "2026-12-02"),
    (104, "pol456", "2026-12-02"),
    (105, "POL789", "2026-12-03"),
    (106, "POL999", "2026-12-04")
]

hash_table = ClaimHashTable()

print("CLAIM PROCESSING")

for claim_id, policy, date in claims:

    result = hash_table.add_claim(claim_id, policy, date)

    if result:
        print("Claim", claim_id, "- New claim")
    else:
        print("Claim", claim_id, "- Possible duplicate detected")

hash_table.display_duplicates()


# Empty input test
print("\nEMPTY INPUT TEST")

empty_table = ClaimHashTable()
empty_table.display_duplicates()


# Duplicate test
print("\nDUPLICATE TEST")

test_table = ClaimHashTable()

test_table.add_claim(201, "ABC100", "2026-11-10")
test_table.add_claim(202, " abc100 ", "2026-11-10")

test_table.display_duplicates()
