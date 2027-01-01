from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

data = pd.read_csv(PROJECT_ROOT / "data/Example_Data/observables.csv")
data["m"] = np.abs(data["M"]) / (data["L"]**2)

grouped = data.groupby(["L", "T"])

T_vals = []
m_mean = []
m_std = []
L_vals = []

for (L, T), group in grouped:
    T_vals.append(T)
    m_mean.append(group["m"].mean())
    m_std.append(group["m"].std())
    L_vals.append(L)

T_vals = np.array(T_vals)
m_mean = np.array(m_mean)
m_std = np.array(m_std)
L_vals = np.array(L_vals)

for L in np.unique(L_vals):
    mask = L_vals == L
    plt.errorbar(T_vals[mask], m_mean[mask], yerr=m_std[mask], fmt='o', label=f"L={L}")

plt.xlabel("Temperature")
plt.ylabel("Magnetization per Spin")
plt.legend()
plt.show()
