#Greedy Algorithm and Dynamic Programming

# PART 1: GREEDY ALGORITHM

def greedy_refund(amount, denominations):

    denominations = sorted(denominations, reverse=True)

    result = {}
    total_coins = 0

    for coin in denominations:

        count = amount // coin

        if count > 0:
            result[coin] = count
            total_coins += count

            amount = amount % coin

    if amount != 0:
        return None, -1

    return result, total_coins


# Test Greedy with Indian denominations

print("===== GREEDY ALGORITHM =====")

amount = 786

denominations = [500, 200, 100, 50, 20, 10, 5, 2, 1]

result, total = greedy_refund(amount, denominations)

print("Refund Amount: Rs.", amount)
print("Selected Denominations:")

for coin, count in result.items():
    print("Rs.", coin, "x", count)

print("Total Notes/Coins:", total)


# PART 2: EXAMPLE WHERE GREEDY FAILS

print("\n===== GREEDY FAILURE EXAMPLE =====")

amount = 6

denominations = [4, 3, 1]

result, total = greedy_refund(amount, denominations)

print("Refund Amount:", amount)
print("Denominations:", denominations)
print("Greedy Result:", result)
print("Greedy Coin Count:", total)


# PART 3: DYNAMIC PROGRAMMING

def dp_refund(amount, denominations):

    # Initialize DP array
    dp = [float('inf')] * (amount + 1)

    # Base case
    dp[0] = 0

    # Store the last coin used
    coin_used = [0] * (amount + 1)

    # Calculate minimum coins for each amount
    for i in range(1, amount + 1):

        for coin in denominations:

            if coin <= i:

                if dp[i - coin] + 1 < dp[i]:

                    dp[i] = dp[i - coin] + 1
                    coin_used[i] = coin

    # Check if amount is possible
    if dp[amount] == float('inf'):
        return -1, []

    # Reconstruct selected coins
    selected_coins = []
    remaining = amount

    while remaining > 0:

        coin = coin_used[remaining]

        if coin == 0:
            return -1, []

        selected_coins.append(coin)
        remaining -= coin

    return dp[amount], selected_coins


# PART 4: TEST DYNAMIC PROGRAMMING

print("\n===== DYNAMIC PROGRAMMING =====")

amount = 6
denominations = [4, 3, 1]

minimum_coins, selected_coins = dp_refund(
    amount, denominations
)

print("Refund Amount:", amount)
print("Denominations:", denominations)
print("Selected Coins:", selected_coins)
print("Minimum Coins Required:", minimum_coins)


# PART 5: COMPARE BOTH ALGORITHMS

print("\n===== FINAL COMPARISON =====")

print("Greedy Coin Count:", total)
print("DP Minimum Coin Count:", minimum_coins)

if total > minimum_coins:
    print("Dynamic Programming gives the optimal solution.")
else:
    print("Both approaches give the same result.")
