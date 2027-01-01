from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv(PROJECT_ROOT / "data/Example_Data/observables.csv")

grouped = data.groupby(["L", "T"])

T_vals = []
C_mean = []
C_err = []
L_vals = []

for (L, T), group in grouped:
    E = group["E"].values
    N = L**2

    C = (np.mean(E**2) - np.mean(E)**2) / (T**2 * N)

    C_samples = ((E - np.mean(E))**2) / (T**2 * N)
    C_std = np.std(C_samples)
    C_sem = C_std / np.sqrt(len(C_samples))

    T_vals.append(T)
    C_mean.append(C)
    C_err.append(C_sem)
    L_vals.append(L)

T_vals = np.array(T_vals)
C_mean = np.array(C_mean)
C_err = np.array(C_err)
L_vals = np.array(L_vals)

for L in np.unique(L_vals):
    mask = L_vals == L
    plt.errorbar(T_vals[mask], C_mean[mask], yerr=C_err[mask], fmt='o', label=f"L={L}")

plt.xlabel("Temperature")
plt.ylabel("Specific Heat per Spin")
plt.legend()
plt.show()
