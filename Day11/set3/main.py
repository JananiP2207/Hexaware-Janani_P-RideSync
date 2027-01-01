# Insurance Premium Calculator
# Applicant details
print("--------------------------------")
print("task1")
print("--------------------------------")

name: str = "Arun"
age: int = 30
weight: float = 75.0
height: float = 1.75
smoker: bool = False
policy_term: int = 20

# Calculate BMI

bmi: float = weight / (height ** 2)

print(f"Applicant Name: {name}")
print(f"Age: {age}")
print(f"Weight: {weight} kg")
print(f"Height: {height} m")
print(f"BMI: {bmi:.2f}")

# BMI classification using nested if statements

if bmi < 18.5:

    bmi_category: str = "Underweight"

    if bmi < 16:
        loading: float = 0.10
    else:
        loading = 0.05

elif bmi < 25:

    bmi_category = "Normal"
    loading = 0.0

elif bmi < 30:

    bmi_category = "Overweight"
    loading = 0.10

else:

    bmi_category = "Obese"

    if bmi >= 35:
        loading = 0.30
    else:
        loading = 0.20

print(f"BMI Category: {bmi_category}")
print(f"Premium Loading: {loading * 100:.2f}%")

print("--------------------------------")
print("task2")
print("--------------------------------")
# Base premium using match-case guards

base_premium: float = 0.0

match age:

    case x if 18 <= x <= 30:
        match policy_term:
            case 10:
                base_premium = 5000.0
            case 20:
                base_premium = 7000.0

    case x if 31 <= x <= 45:
        match policy_term:
            case 10:
                base_premium = 7000.0
            case 20:
                base_premium = 9000.0

    case x if 46 <= x <= 60:
        match policy_term:
            case 10:
                base_premium = 10000.0
            case 20:
                base_premium = 13000.0

    case _:
        base_premium = 0.0

print(f"Base Premium: Rs.{base_premium:.2f}")

print("--------------------------------")
print("task3")
print("--------------------------------")
# Final premium calculation

smoker_loading: float = 0.20 if smoker else 0.0

# Calculate BMI loading and smoker loading

total_loading: float = loading + smoker_loading

# Calculate final premium

final_premium: float = base_premium * (1 + total_loading)

# Eligibility conditions

age_eligible: bool = 18 <= age <= 60

term_eligible: bool = policy_term in [10, 20]

# Logical operator AND checks both conditions

if age_eligible and term_eligible and base_premium > 0:

    decision: str = "Insurance Approved"

else:

    decision = "Insurance Rejected"

print("\n========== INSURANCE PREMIUM DETAILS ==========")

print(f"Base Premium: Rs.{base_premium:.2f}")
print(f"BMI Loading: {loading * 100:.2f}%")
print(f"Smoker Loading: {smoker_loading * 100:.2f}%")
print(f"Final Premium: Rs.{final_premium:.2f}")
print(f"Decision: {decision}")

print("--------------------------------")
print("task4")
print("--------------------------------")
applicants = [
    ("Arun", 30, 75, 1.75, False, 20),
    ("Bala", 25, 60, 1.65, False, 10),
    ("Charan", 40, 80, 1.70, True, 20),
    ("Divya", 35, 55, 1.60, False, 10),
    ("Esha", 50, 70, 1.68, False, 20),
    ("Farhan", 28, 65, 1.72, False, 10),
    ("Gokul", 45, 85, 1.75, True, 20),
    ("Hari", 32, 68, 1.70, False, 10)
]

print("BATCH VALIDATION")
print("----------------")

for name, age, weight, height, smoker, policy_term in applicants:

    if age < 18 or age > 60 or policy_term not in [10, 20]:
        print(f"{name}: Ineligible applicant found.")
        break

    bmi = weight / (height ** 2)

    print(f"{name}: Valid | BMI = {bmi:.2f}")

else:
    print("All 8 applicants passed validation.")

print("--------------------------------")
print("task5")
print("--------------------------------")
print("\nTYPE CONVERSION ERROR HANDLING")
print("--------------------------------")

try:
    age_input = input("Enter your age: ")

    if age_input.strip() == "":
        print("Error: Age cannot be empty.")
    else:
        age = int(age_input)
        print(f"Your age is {age}")

except ValueError:
    print("Error: Please enter a valid whole number.")