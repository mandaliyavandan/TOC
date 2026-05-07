import time
import itertools

def brute_force_search(arr, target):
    for perm in itertools.permutations(arr):
        for i in range(len(perm)):
            if perm[i] == target:
                return i
    return -1

# Warning: very slow for large inputs
arr = [1, 2, 3, 4]
target = 4

start = time.time()
result = brute_force_search(arr, target)
end = time.time()

print("Index:", result)
print("Time:", end - start)