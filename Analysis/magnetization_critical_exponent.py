from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv(PROJECT_ROOT / "data/Part3_Data/observables.csv")

rows = []

for L in sorted(data["L"].unique()):
    group = data[data["L"] == L]

    N = L**2
    m = np.abs(group["M"].values) / N

    m_mean = np.mean(m)
    m_std = np.std(m, ddof=1)
    m_sem = m_std / np.sqrt(len(m))

    rows.append((L, m_mean, m_sem))

rows = np.array(rows, dtype=float)

L_vals = rows[:, 0]
m_vals = rows[:, 1]
m_errs = rows[:, 2]

logL = np.log(L_vals)
logm = np.log(m_vals)

# propagate error: d(ln m) = dm / m
logm_err = m_errs / m_vals

# weighted linear fit
weights = 1 / logm_err
coeffs = np.polyfit(logL, logm, 1, w=weights)
slope, intercept = coeffs

fit_y = slope * logL + intercept

# estimate slope uncertainty
n = len(logL)
residuals = logm - fit_y
s_err = np.sqrt(np.sum(residuals**2) / (n - 2))
x_mean = np.mean(logL)
Sxx = np.sum((logL - x_mean)**2)
slope_err = s_err / np.sqrt(Sxx)

print(f"slope = {slope:.6f} ± {slope_err:.6f}")
print(f"beta/nu = {-slope:.6f} ± {slope_err:.6f}")

plt.errorbar(logL, logm, yerr=logm_err, fmt='o', label="Data")
plt.plot(logL, fit_y, label=f"Fit: slope = {slope:.3f}")
plt.xlabel("log(L)")
plt.ylabel("log(m)")
plt.legend()
plt.show()
