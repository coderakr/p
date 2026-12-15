def f(x):
    return (x+3) ** 2

def df(x):
    return 2 * (x+3)

x = 2
learning_rate = 0.1
iteration = 100

for i in range(100):
    x = x - learning_rate * df(x)

print("min value of x: ", round(x,4))
print("minima: ", round(f(x),4))