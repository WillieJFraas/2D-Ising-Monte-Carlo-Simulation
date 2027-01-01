from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv(PROJECT_ROOT / "data/Part3_Data/observables.csv")

rows = []

for L in sorted(data["L"].unique()):
    group = data[data["L"] == L]

    M = group["M"].values
    N = L**2
    T = group["T"].iloc[0]

    chi = (np.mean(M**2) - np.mean(M)**2) / (T * N)

    # estimate uncertainty
    chi_samples = ((M - np.mean(M))**2) / (T * N)
    chi_std = np.std(chi_samples, ddof=1)
    chi_sem = chi_std / np.sqrt(len(chi_samples))

    rows.append((L, chi, chi_sem))

rows = np.array(rows, dtype=float)

L_vals = rows[:, 0]
chi_vals = rows[:, 1]
chi_errs = rows[:, 2]

# log transform
logL = np.log(L_vals)
logchi = np.log(chi_vals)

# error propagation
logchi_err = chi_errs / chi_vals

# weighted fit
weights = 1 / logchi_err
coeffs = np.polyfit(logL, logchi, 1, w=weights)
slope, intercept = coeffs

fit_y = slope * logL + intercept

# slope uncertainty
n = len(logL)
residuals = logchi - fit_y
s_err = np.sqrt(np.sum(residuals**2) / (n - 2))
x_mean = np.mean(logL)
Sxx = np.sum((logL - x_mean)**2)
slope_err = s_err / np.sqrt(Sxx)

print(f"slope = {slope:.6f} ± {slope_err:.6f}")
print(f"gamma/nu = {slope:.6f} ± {slope_err:.6f}")

# plot
plt.errorbar(logL, logchi, yerr=logchi_err, fmt='o', label="Data")
plt.plot(logL, fit_y, label=f"Fit: slope = {slope:.3f}")
plt.xlabel("log(L)")
plt.ylabel("log(chi)")
plt.legend()
plt.show()
