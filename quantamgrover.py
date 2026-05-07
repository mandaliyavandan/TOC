import random
import time
import math

def quantum_search_simulation(arr, target):
    n = len(arr)
    steps = int(math.sqrt(n))

    start = time.time()

    # quantum-like search
    for _ in range(steps):
        index = random.randint(0, n - 1)
        if arr[index] == target:
            end = time.time()
            return index, end - start

    # fallback (ensures result)
    for i in range(n):
        if arr[i] == target:
            end = time.time()
            return i, end - start

    return -1, time.time() - start


arr = list(range(1000))
target = 999

index, time_taken = quantum_search_simulation(arr, target)

print("Quantum Simulated Index:", index)
print("Quantum Simulated Time:", time_taken)