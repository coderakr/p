# Write a program for analysis of quick sort by using deterministic and randomized variant.
import random
import time

# Partition function
def partition(arr, low, high):
    global comparisons

    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        comparisons += 1

        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]

    return i + 1


# Deterministic Quick Sort
def deterministic_quicksort(arr, low, high):
    if low < high:
        p = partition(arr, low, high)

        deterministic_quicksort(arr, low, p - 1)
        deterministic_quicksort(arr, p + 1, high)


# Randomized Quick Sort
def randomized_quicksort(arr, low, high):
    if low < high:
        # Select random pivot
        r = random.randint(low, high)

        # Move random pivot to last position
        arr[r], arr[high] = arr[high], arr[r]

        p = partition(arr, low, high)

        randomized_quicksort(arr, low, p - 1)
        randomized_quicksort(arr, p + 1, high)


# Main program
arr = list(map(int, input("Enter elements: ").split()))

arr1 = arr.copy()
arr2 = arr.copy()

# Deterministic Quick Sort
comparisons = 0
start = time.perf_counter()

deterministic_quicksort(arr1, 0, len(arr1) - 1)

end = time.perf_counter()

print("\nDeterministic Quick Sort")
print("Sorted array:", arr1)
print("Comparisons:", comparisons)
print("Execution time:", end - start, "seconds")


# Randomized Quick Sort
comparisons = 0
start = time.perf_counter()

randomized_quicksort(arr2, 0, len(arr2) - 1)

end = time.perf_counter()

print("\nRandomized Quick Sort")
print("Sorted array:", arr2)
print("Comparisons:", comparisons)
print("Execution time:", end - start, "seconds")



# Complexity	Deterministic	Randomized
# Best-case time	O(n log n)	O(n log n)
# Average-case time	O(n log n)	O(n log n)
# Worst-case time	O(n²)	O(n²)
# Average auxiliary space	O(log n)	O(log n)
# Worst-case auxiliary space	O(n)	O(n)
# Pivot selection	Fixed	Random