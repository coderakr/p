
# Initialize parameters
cur_x = 3
rate = 0.01
precision = 0.000001
previous_step_size = 1
max_iters = 10000
iters = 0

# Function and its derivative
f = lambda x: (x + 5)**2
df = lambda x: 2 * (x + 5)

# Gradient Descent
while previous_step_size > precision and iters < max_iters:
    prev_x = cur_x
    cur_x = cur_x - rate * df(prev_x)

    previous_step_size = abs(cur_x - prev_x)
    iters += 1

print("The local minimum occurs at", cur_x)
print("Minimum value is", f(cur_x))
