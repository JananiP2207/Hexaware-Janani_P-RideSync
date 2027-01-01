# Loan Eligibility Engine
# Applicant details
print("task 1")
print("--------------------------------")
name: str = "Arun"
age: int = 25
monthly_income: float = 50000.0
emi: float = 12000.0
credit_score: int = 750
employment_type: str = "salaried"
existing_loans: int = 1

# Display applicant details

print(f"Applicant Name: {name}")
print(f"Age: {age}")
print(f"Monthly Income: Rs.{monthly_income:.2f}")
print(f"Monthly EMI: Rs.{emi:.2f}")
print(f"Credit Score: {credit_score}")
print(f"Employment Type: {employment_type}")
print(f"Existing Loans: {existing_loans}")

print("--------------------------------")
print("task2")
print("--------------------------------")
# Rule 1: Age eligibility

if age < 21:
    age_status: bool = False
    print(f"Age Status: Not Eligible")
elif age <= 60:
    age_status = True
    print(f"Age Status: Eligible")
else:
    age_status = False
    print(f"Age Status: Not Eligible")


# Rule 2: Income-to-EMI ratio

if emi <= 0:
    income_status: bool = False
elif monthly_income >= (3 * emi):
    income_status = True
else:
    income_status = False

print(f"Income Status: {'Eligible' if income_status else 'Not Eligible'}")


# Rule 3: Credit score

if credit_score >= 750:
    credit_status: bool = True
    credit_band: str = "Excellent"
elif credit_score >= 700:
    credit_status = True
    credit_band = "Good"
elif credit_score >= 650:
    credit_status = True
    credit_band = "Fair"
else:
    credit_status = False
    credit_band = "Poor"

print(f"Credit Score Band: {credit_band}")


# Rule 4: Employment type

if employment_type.lower() == "salaried":
    employment_status: bool = True
elif employment_type.lower() == "self-employed":
    employment_status = True
else:
    employment_status = False

print(f"Employment Status: {'Eligible' if employment_status else 'Not Eligible'}")


# Rule 5: Existing loan limit

if existing_loans <= 2 and existing_loans >= 0:
    loan_status: bool = True
else:
    loan_status = False

print(f"Existing Loan Status: {'Eligible' if loan_status else 'Not Eligible'}")


# Rule 6: Final decision using nested conditions

if age_status:
    if income_status:
        if credit_status:
            if employment_status:
                if loan_status:
                    decision: str = "LOAN APPROVED"
                else:
                    decision = "LOAN REJECTED"
            else:
                decision = "LOAN REJECTED"
        else:
            decision = "LOAN REJECTED"
    else:
        decision = "LOAN REJECTED"
else:
    decision = "LOAN REJECTED"

print(f"\nFinal Loan Decision: {decision}")

print("--------------------------------")
print("task3")
print("--------------------------------")
# Rule 3: Credit score band mapping using match/case

match credit_band:

    case "Excellent":
        interest_rate: float = 7.5
        loan_product: str = "Premium Personal Loan"

    case "Good":
        interest_rate = 8.5
        loan_product = "Standard Personal Loan"

    case "Fair":
        interest_rate = 10.0
        loan_product = "Basic Personal Loan"

    case "Poor":
        interest_rate = 12.0
        loan_product = "High Risk Loan"

    case _:
        interest_rate = 0.0
        loan_product = "Not Available"

print(f"Interest Rate: {interest_rate:.2f}%")
print(f"Loan Product: {loan_product}")

print("--------------------------------")
print("task4")
print("--------------------------------")
# Step 6: Process 10 applicants using loops

applicants: list[tuple[str, int, float, float, int, str, int]] = [
    ("Arun", 25, 50000, 12000, 750, "salaried", 1),
    ("Bala", 19, 30000, 8000, 720, "salaried", 0),
    ("Charan", 35, 60000, 15000, 680, "self-employed", 1),
    ("David", 45, 40000, 10000, 780, "salaried", 2),
    ("Ezhil", 28, 25000, 5000, 620, "salaried", 0),
    ("Farhan", 32, 70000, 20000, 800, "salaried", 1),
    ("Gokul", 40, 55000, 15000, 710, "self-employed", 2),
    ("Hari", 22, 35000, 9000, 690, "salaried", 1),
    ("Ishan", 29, 45000, 12000, 760, "salaried", 0),
    ("John", 50, 80000, 25000, 730, "self-employed", 1)
]

approval_count: int = 0
daily_approval_limit: int = 3

print("\n----- DAILY LOAN PROCESSING -----")

for applicant in applicants:

    name, age, income, emi, score, employment, loans = applicant

    # Skip invalid records
    if age < 0 or income <= 0 or emi <= 0 or score < 300 or score > 850 or loans < 0:
        print(f"{name}: Invalid Applicant Record")
        continue

    # Check loan eligibility
    if (21 <= age <= 60 and
        income >= 3 * emi and
        score >= 650 and
        employment.lower() in ["salaried", "self-employed"] and
        loans <= 2):

        print(f"{name}: LOAN APPROVED")
        approval_count += 1

    else:
        print(f"{name}: LOAN REJECTED")

    # Stop when daily approval limit is reached
    if approval_count >= daily_approval_limit:
        print(f"\nDaily approval limit reached: {daily_approval_limit}")
        break

else:
    print("\nAll applicant records processed successfully.")

print(f"Total Approved Loans: {approval_count}")
