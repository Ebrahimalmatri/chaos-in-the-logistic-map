import numpy as np
import matplotlib.pyplot as plt


def calculate_lyapunov(r):
    x = 0.2
    total = 0
    N = 1000

    for i in range(1000):
        x = r * x * (1 - x)

    for i in range(N):
        total += np.log(abs(r * (1 - 2 * x)))
        x = r * x * (1 - x)

    return total / N


r_values = np.linspace(2.5, 4, 500)
results = []

for r in r_values:
    results.append(calculate_lyapunov(r))

plt.plot(r_values, results, color="black")
plt.axhline(0, color="gray", linestyle="--")

plt.xlabel("r")
plt.ylabel("Lyapunov exponent")
plt.title("Chaos in the Logistic Map")
plt.grid(alpha=0.3)
plt.show()