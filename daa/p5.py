# Write a program to generate binomial coefficients using dynamic programming.

n, k = map(int, input("Enter n and k: ").split())

if n < 0 or k < 0 or k > n:
    print("Invalid input")
else:
    dp = [[0] * (k + 1) for _ in range(n + 1)]

    for i in range(n + 1):
        for j in range(min(i, k) + 1):
            if j == 0 or j == i:
                dp[i][j] = 1
            else:
                dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j]

    print("Binomial coefficient:", dp[n][k])


# A binomial coefficient represents the number of ways to choose k elements from a set of n distinct elements, where the order of selection does not matter.

#  Binomial coefficients can be generated using Dynamic Programming (DP) based on Pascal's Triangle.

#  The binomial coefficient is denoted by \(\binom{n}{k}\), which represents the number of ways to choose \(k\) items from \(n\) items.

#  Steps:
#  1. Create a DP table of size \((n+1)\times(k+1)\).
#  2. Set the first coefficient of every row to 1.
#  3. Set the coefficient to 1 when \(i=j\).
#  4. Calculate other coefficients using the recurrence relation.
#  5. Return dp[n][k].



# using recursion
# def binomial(n, k):
#     if k == 0 or k == n:
#         return 1

#     return binomial(n - 1, k - 1) + binomial(n - 1, k)

# n = int(input("Enter n: "))
# k = int(input("Enter k: "))

# print("Binomial Coefficient:", binomial(n, k))