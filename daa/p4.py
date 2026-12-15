# 1. Write a program to solve a 0-1 Knapsack problem using dynamic programming or branch and bound strategy.


weight = [1, 3, 4, 5]
value = [1, 4, 5, 7]

n = len(weight)
W = 7

dp = [[0] * (W + 1) for _ in range(n + 1)]

for i in range(1, n + 1):
    for w in range(W + 1):
        if weight[i - 1] <= w:
            dp[i][w] = max(
                dp[i - 1][w],
                value[i - 1] + dp[i - 1][w - weight[i - 1]]
            )
        else:
            dp[i][w] = dp[i - 1][w]

print("Maximum value:", dp[n][W])

# Reconstruct selected items
selected = []
w = W

for i in range(n, 0, -1):
    if dp[i][w] != dp[i - 1][w]:
        selected.append(i)
        w -= weight[i - 1]

print("Selected items:", *selected)


# The 0/1 Knapsack Problem using Dynamic Programming aims to maximize the total value of items placed in a knapsack with a limited capacity. Each item can either be selected completely (1) or not selected (0); fractions are not allowed.
# 1. Algorithm
# 1. Initialize a DP table dp[n+1][W+1] with zeros.
# 2. For each item, consider every capacity from 1 to W.
# 3. If the item's weight exceeds the current capacity, skip it.
# 4. Otherwise, choose the maximum of:
#    - Excluding the item.
#    - Including the item and adding its value to the best solution for the remaining capacity.
# 5. The answer is dp[n][W].



# Output
# Maximum value: 9
# Selected items: 3 2


# The selected items are item 3 (weight 4, value 5) and item 2 (weight 3, value 4).
# - Total weight: \(4+3=7\)
# - Maximum value: \(5+4=9\)
# 5. Complexity analysis
# For \(n\) items and capacity \(W\):
# - Time complexity: \(O(nW)\)
# - Space complexity: \(O(nW)\)