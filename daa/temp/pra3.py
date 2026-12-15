# Write a program to solve a fractional Knapsack problem using a greedy method.

items = [
    (10, 60),   # (weight, value)
    (20, 100),
    (30, 120)
]

capacity = 50

# Sort by value-to-weight ratio in descending order
items.sort(key=lambda item: item[1] / item[0], reverse=True)

total_value = 0.0

for weight, value in items:
    if capacity == 0:
        break

    if weight <= capacity:
        total_value += value
        capacity -= weight
    else:
        total_value += (value / weight) * capacity
        capacity = 0

print("Maximum value:", total_value)


# The goal is to maximize the total value of items placed in a knapsack with a limited capacity. You can take a fraction of an item if the entire item does not fit.
# 1. Greedy approach
# 1. Calculate the value-to-weight ratio for each item: \(\frac{\text{value}}{\text{weight}}\).
# 2. Sort items in descending order of this ratio.
# 3. Take as much as possible of the highest-ratio item.
# 4. Continue until the knapsack is full.
