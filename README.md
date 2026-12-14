# Chaos in the Logistic Map

How quickly can two nearly identical populations diverge? This project explores that question using the logistic map, x[n+1] = r * x[n] * (1 - x[n]).

| Script | What it shows |
| --- | --- |
| logistic_map.py | Compares 100 iterations starting at 0.2 and 0.200001 with r = 3.8. |
| bifurcation.py | Plots the last 100 iterates for each of 2,000 growth rates from 2.5 to 4. |
| lyapunov.py | Plots the Lyapunov exponent for 500 growth rates. Positive values indicate sensitivity to initial conditions. |

At r = 4, my numerical estimate of the Lyapunov exponent was 0.693, close to ln(2). A tiny initial difference typically doubles per iteration on a geometric-average basis while the trajectories are close.

## Run the comparison

From this folder, run:

```bash
python -m pip install numpy matplotlib
python logistic_map.py
```

Run either of the other scripts by substituting its filename in the second command.
