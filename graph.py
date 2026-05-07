import matplotlib.pyplot as plt

n = [4, 10, 100, 1000]
classical = [0.0001, 0.0005, 0.005, 0.05]
np_time = [0.002, 0.5, 5, 50]
quantum = [0.00005, 0.0002, 0.001, 0.003]

plt.plot(n, classical, marker='o', label="Classical O(n)")
plt.plot(n, np_time, marker='o', label="NP O(n!)")
plt.plot(n, quantum, marker='o', label="Quantum O(√n)")

plt.xlabel("Input Size")
plt.ylabel("Time")
plt.title("Performance Comparison")

plt.legend()

plt.savefig("graph.png")  # VERY IMPORTANT
plt.show()