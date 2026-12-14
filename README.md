# Chaos in the Logistic Map

How quickly can two nearly identical populations diverge? This project explores that question using the logistic map, x[n+1] = r * x[n] * (1 - x[n]).

| Script | What it shows |
| --- | --- |
| logistic_map.py | Compares 100 iterations starting at 0.2 and 0.200001 with r = 3.8. |
| bifurcation.py | Plots the last 100 iterates for each of 2,000 growth rates from 2.5 to 4. |
| lyapunov.py | Plots the Lyapunov exponent for 500 growth rates. Positive values indicate sensitivity to initial conditions. |

At r = 4, my numerical estimate of the Lyapunov exponent was 0.693, close to ln(2). A tiny initial difference typically doubles per iteration on a geometric-average basis while the trajectories are close.

## Results

### 1. How long do the two trajectories agree?

![Two population trajectories that initially overlap and later diverge](sensitivity.png)

At r = 3.8 the initial populations differ by just 0.000001. The solid and dashed lines overlap at first, then separate even though both follow the same rule.

### 2. Which populations recur?

![Bifurcation diagram showing branches and dense bands as the growth rate increases](bifurcation.png)

Read one vertical slice at a time. At r = 3.2 the two dots mark a cycle that alternates between two population values. Near r = 3.83, three branches briefly emerge from the surrounding chaotic bands.

### 3. Where do small differences grow?

![Lyapunov exponent versus growth rate with a dashed horizontal line at zero](lyapunov.png)

Above the dashed zero line, small differences grow on average. The dip below zero near r = 3.83 corresponds to the periodic window visible in the bifurcation diagram.

## Run the comparison

From this folder, run:

```bash
python -m pip install numpy matplotlib
python logistic_map.py
```

Run either of the other scripts by substituting its filename in the second command.
