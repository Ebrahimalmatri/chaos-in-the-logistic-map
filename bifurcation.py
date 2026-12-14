import numpy as np
import matplotlib.pyplot as plt

r_values = np.linspace(2.5, 4, 2000)

for r in r_values:
    x = 0.2

    for i in range(1000):
        x = r * x * (1 - x)

        if i >= 900:
            plt.plot(r, x, ".", markersize=0.3, color="black")

plt.xlabel("Growth Parameter (r)")
plt.ylabel("Population (x)")
plt.title("Logistic Map - Bifurcation Diagram")
plt.show()