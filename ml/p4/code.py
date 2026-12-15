# Implement Gradient Descent Algorithm to find the local minima of a function.
# For example, find the local minima of the function y=(x+3)² starting from the point x=2.

# Function
def f(x):
    return (x + 3) ** 2

# Derivative of function
def df(x):
    return 2 * (x + 3)

# Initial values
x = 2
learning_rate = 0.1
iterations = 100

# Gradient Descent
for i in range(iterations):
    x = x - learning_rate * df(x)

# Print result
print("Local minima at x =", round(x, 4))
print("Minimum value of y =", round(f(x), 4))


# Gradient Descent is an iterative optimization algorithm used to minimize a function by repeatedly moving in the opposite direction of its gradient.

# Gradient Descent is used to minimize the loss function by updating model weights, thereby improving prediction accuracy.
