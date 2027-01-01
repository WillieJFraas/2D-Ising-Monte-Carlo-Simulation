
# 2D Ising Monte Carlo Simulation

## Project Overview

Computational investigation of the two-dimensional Ising model using Wolff cluster Monte Carlo sampling, finite-size scaling, critical exponent estimation, statistical regression and Python-based data analysis.

Completed as an undergraduate physics project at the University of Ottawa.

## Computational Methodology

- Wolff cluster Monte Carlo sampling
- Periodic boundary conditions
- Lattice dimensions ranging from 8 × 8 to 128 × 128
- Analysis of 266,340 simulation observations
- Weighted log-log regression
- Bootstrap uncertainty estimation
- Binder cumulant analysis
- Finite-size scaling

## Phase Transition Visualization

![Spin Configurations](figures/spin_configurations/spin_configurations_vs_temperature.png)

Spin configurations below, near and above the theoretical critical temperature.

## Key Results

| Parameter | Numerical Result | Theoretical Value |
|---|---:|---:|
| Magnetization exponent ratio | 0.125 | 0.125 |
| Susceptibility exponent ratio | 1.751 | 1.750 |
| Critical temperature (approx.) | 2.269 | 2.269 |

### Binder Cumulant Analysis

![Binder Cumulant](figures/finite_size_scaling/binder_cumulant.png)

### Magnetization Scaling

![Magnetization Scaling](figures/finite_size_scaling/magnetization_scaling.png)

### Susceptibility Scaling

![Susceptibility Scaling](figures/finite_size_scaling/susceptibility_scaling.png)

## Repository Structure

- `simulation/` — Monte Carlo engine and simulation parameters
- `analysis/` — Statistical analysis and regression
- `visualization/` — Spin configuration visualization
- `data/` — Simulation observations and spin configurations
- `figures/` — Thermodynamic and finite-size scaling results

## Technologies

Python, NumPy, SciPy, Pandas, Matplotlib and tqdm.

## Installation and Reproducibility

Install the required Python dependencies:

```bash
python3 -m pip install -r requirements.txt
```

The original and reconstructed simulation datasets are
provided in the data directory.

To reproduce the critical exponent calculations:

```bash
python3 Analysis/magnetization_critical_exponent.py
python3 Analysis/susceptibility_critical_exponent.py
```

To reproduce the Binder cumulant analysis:

```bash
python3 Analysis/binder_cumulant_vs_temperature.py
```

Independent Monte Carlo simulations may produce slightly
different numerical results due to stochastic sampling.

## Contributions and Attribution

Project contributions include simulation configuration, statistical analysis, critical exponent estimation, data visualization and interpretation of numerical results.

The underlying Wolff simulation engine was supplied as part of the university coursework and is not claimed as original work.

## Scientific Limitations

The analysis is subject to finite-size effects, sampling limitations and statistical uncertainty.

The temperature-sweep observations were reconstructed from 340 original saved spin configurations and numerically verified against the original aggregated results.

The signed-magnetization susceptibility estimator includes fluctuations between positive and negative magnetization states at zero external field. Further statistical validation of uncertainty estimates is warranted.

## Author

Willie J. Fraas

Physics — University of Ottawa
