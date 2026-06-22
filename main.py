import math
import time
import matplotlib.pyplot as plt

# ---------- Interpolation Search Function ----------
def interpolation_search(arr, key):
    low, high = 0, len(arr) - 1
    comparisons = 0

    while low <= high and key >= arr[low] and key <= arr[high]:
        comparisons += 1

        if low == high:
            if arr[low] == key:
                return low, comparisons
            return -1, comparisons

        # Interpolation formula
        pos = low + int(((high - low) / (arr[high] - arr[low])) * (key - arr[low]))

        if arr[pos] == key:
            return pos, comparisons
        if arr[pos] < key:
            low = pos + 1
        else:
            high = pos - 1

    return -1, comparisons


# ---------- Main Program ----------
print("Interpolation Search on Uniformly Distributed Data")
print("--------------------------------------------------")

n = int(input("Enter the number of elements to generate: "))

# Generate uniformly distributed sorted array
arr = [i * 10 for i in range(1, n + 1)]
print("\nUniform Sorted Array Generated Successfully.")

key = int(input("Enter the element to search: "))

# Execution time measurement
start_time = time.perf_counter()
result, comparisons = interpolation_search(arr, key)
end_time = time.perf_counter()

execution_time = (end_time - start_time) * 1e6  # microseconds

# ---------- Display Results ----------
if result != -1:
    print(f"\nElement {key} found at index {result}")
else:
    print(f"\nElement {key} not found")

print(f"Number of comparisons performed: {comparisons}")
print(f"Execution Time: {execution_time:.4f} microseconds")
print("\nSpace Complexity: O(1)")
print("Best Case Time Complexity    : O(1)")
print("Average Case Time Complexity : O(log log n)")
print("Worst Case Time Complexity   : O(n)")

# ---------- Line Graph: Execution Time vs Input Size ----------
sizes = [100, 500, 1000, 5000, 10000, 50000, 100000]
times = []

for size in sizes:
    arr = [i * 10 for i in range(1, size + 1)]
    start = time.perf_counter()
    interpolation_search(arr, arr[-1])  # search last element
    end = time.perf_counter()
    times.append((end - start) * 1e6)

plt.figure(figsize=(8, 5))
plt.plot(sizes, times, marker='o', color='blue')
plt.title("Interpolation Search Execution Time vs Input Size")
plt.xlabel("Input Size (n)")
plt.ylabel("Execution Time (μs)")
plt.grid(True)
plt.show()
