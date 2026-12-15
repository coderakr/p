def fractional_knapsack(profits, weights, capacity):
    n = len(profits)

    items = []

    for i in range(n):
        ratio = profits[i] / weights[i]
        items.append((ratio, profits[i], weights[i]))

    # Sort items by profit-to-weight ratio
    items.sort(reverse=True)

    max_profit = 0

    for ratio, profit, weight in items:
        if capacity >= weight:
            max_profit += profit
            capacity -= weight
        else:
            max_profit += ratio * capacity
            break

    return max_profit


n = int(input("Enter number of items: "))

profits = list(map(int, input("Enter profits: ").split()))
weights = list(map(int, input("Enter weights: ").split()))

capacity = int(input("Enter knapsack capacity: "))

result = fractional_knapsack(profits, weights, capacity)

print("Maximum profit:", result)



# Enter number of items: 3
# Enter profits: 60 100 120
# Enter weights: 10 20 30
# Enter knapsack capacity: 50
# Maximum profit: 240.0