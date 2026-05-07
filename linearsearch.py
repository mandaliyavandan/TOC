import time

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

# Test
arr = list(range(1000))
target = 999

start = time.time()
result = linear_search(arr, target)
end = time.time()

print("Index:", result)
print("Time:", end - start)