import matplotlib.pyplot as plt
def logistic_map(x, r, iterations):
    results = []
    for i in range(iterations):
        x = r * x * (1 - x)
        results.append(x)
    return results


data = logistic_map(0.2, 3.8, 20)

data1 = logistic_map(0.2, 3.8, 100)
data2 = logistic_map(0.200001, 3.8, 100)

plt.plot(range(1, 101), data1, label="System 1")
plt.plot(range(1, 101), data2, label="System 2", linestyle="--")

plt.xlabel("Iteration")
plt.ylabel("Population")
plt.title("Sensitivity to Initial Conditions")
plt.legend()
plt.grid(True)
plt.show()