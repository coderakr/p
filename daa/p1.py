# Write a program non-recursive and recursive program to calculate
# Fibonacci numbers and analyze their time and space complexity.

# Non-recursive Fibonacci
def iterative(n):
    a, b = 0, 1
    steps = 0

    for i in range(n):
        print(a, end=" ")
        a, b = b, a + b
        steps += 1

    return steps


# Recursive Fibonacci
steps = 0

def recursive(n):
    global steps
    steps += 1

    if n <= 1:
        return n

    return recursive(n - 1) + recursive(n - 2)


n = int(input("Enter number of terms: "))

print("\nNon-recursive Fibonacci:")
count = iterative(n)
print("\nStep count:", count)

print("\nRecursive Fibonacci:")
for i in range(n):
    print(recursive(i), end=" ")

print("\nStep count:", steps)


# Time complexity	O(n)	O(2ⁿ)
# Space complexity	O(1)	O(n)