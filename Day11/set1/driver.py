# Loan Eligibility Driver Script

def check_eligibility(
    age: int,
    income: float,
    emi: float,
    score: int,
    employment: str,
    loans: int
) -> str:

    # Edge case validation
    if age < 0:
        return "Invalid Age"

    if income <= 0:
        return "Invalid Income"

    if emi <= 0:
        return "Invalid EMI"

    if score < 300 or score > 850:
        return "Invalid Credit Score"

    if loans < 0:
        return "Invalid Loan Count"

    # Age condition
    if age < 21 or age > 60:
        return "Rejected"

    # Income-to-EMI condition
    if income < 3 * emi:
        return "Rejected"

    # Credit score condition
    if score < 650:
        return "Rejected"

    # Employment condition
    if employment.lower() not in ["salaried", "self-employed"]:
        return "Rejected"

    # Existing loan condition
    if loans > 2:
        return "Rejected"

    return "Approved"


# Test applicant records
test_applicants: list[tuple[str, int, float, float, int, str, int]] = [

    ("Arun", 25, 50000, 12000, 750, "salaried", 1),

    ("Bala", -5, 30000, 8000, 720, "salaried", 0),

    ("Charan", 30, 0, 5000, 700, "salaried", 1),

    ("David", 35, 45000, 10000, 900, "salaried", 1),

    ("Ezhil", 19, 40000, 10000, 720, "salaried", 0),

    ("Farhan", 40, 60000, 15000, 680, "self-employed", 2)
]


# Print decision table
print("\n========== LOAN ELIGIBILITY DECISION TABLE ==========")

print(f"{'Name':<12} {'Age':<8} {'Income':<12} {'Score':<8} {'Decision':<20}")

print("-" * 65)

for applicant in test_applicants:

    name, age, income, emi, score, employment, loans = applicant

    decision: str = check_eligibility(
        age, income, emi, score, employment, loans
    )

    print(f"{name:<12} {age:<8} {income:<12.2f} {score:<8} {decision:<20}")

print("-" * 65)

print(f"Total Applicants Tested: {len(test_applicants)}")