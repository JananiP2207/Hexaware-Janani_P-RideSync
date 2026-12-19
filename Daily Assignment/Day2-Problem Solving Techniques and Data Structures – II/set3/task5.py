# Task 5: Palindrome Check Using Two Pointers

def is_palindrome(route):

    # Remove separators and convert to lowercase
    cleaned = ""

    for char in route:
        if char.isalnum():
            cleaned += char.lower()

    left = 0
    right = len(cleaned) - 1

    while left < right:

        if cleaned[left] != cleaned[right]:
            return False

        left += 1
        right -= 1

    return True


# Test route descriptions
routes = [
    "MADAM",
    "ABC-CBA",
    "Chennai-Bangalore-Chennai",
    "A-B-C-B-A",
    "DELHI-MUMBAI"
]

print("PALINDROME ROUTE CHECK")

for route in routes:

    result = is_palindrome(route)

    if result:
        print(route, "-> Palindrome")
    else:
        print(route, "-> Not a palindrome")


# Additional tests
print("\nADDITIONAL TESTS")

print("Empty route:", is_palindrome(""))
print("Single hub:", is_palindrome("Chennai"))
print("Mixed case:", is_palindrome("A-b-B-a"))
