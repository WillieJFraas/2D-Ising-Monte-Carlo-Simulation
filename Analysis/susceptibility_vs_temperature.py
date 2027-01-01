from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv(PROJECT_ROOT / "data/Example_Data/observables.csv")

# magnetization per microstate
# since the project uses absolute magnetization in some places,
# keep the fluctuation calculation based on the sampled M values in the file
grouped = data.groupby(["L", "T"])

T_vals = []
chi_mean = []
chi_err = []
L_vals = []

for (L, T), group in grouped:
    M = group["M"].values
    N = L**2

    # specific susceptibility per spin
    chi = (np.mean(M**2) - np.mean(M)**2) / (T * N)

    # rough uncertainty estimate
    chi_samples = ((M - np.mean(M))**2) / (T * N)
    chi_std = np.std(chi_samples, ddof=1)
    chi_sem = chi_std / np.sqrt(len(chi_samples))

    T_vals.append(T)
    chi_mean.append(chi)
    chi_err.append(chi_sem)
    L_vals.append(L)

T_vals = np.array(T_vals)
chi_mean = np.array(chi_mean)
chi_err = np.array(chi_err)
L_vals = np.array(L_vals)

for L in np.unique(L_vals):
    mask = L_vals == L
    order = np.argsort(T_vals[mask])
    plt.errorbar(
        T_vals[mask][order],
        chi_mean[mask][order],
        yerr=chi_err[mask][order],
        fmt='o',
        label=f"L={L}"
    )

plt.xlabel("Temperature")
plt.ylabel("Susceptibility per Spin")
plt.legend()
plt.show()
