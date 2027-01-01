from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
FIGURES = PROJECT_ROOT / "figures"
FIGURES.mkdir(exist_ok=True)

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# -----------------------------
# Load raw data
# -----------------------------
df = pd.read_csv(PROJECT_ROOT / "data/Example_Data/observables.csv")

print("Columns:")
print(df.columns.tolist())
print("\nFirst few rows:")
print(df.head())

# Keep only B = 0 if needed
df = df[df["B"] == 0].copy()

# Keep only L values you want
wanted_L = [8, 32]
df = df[df["L"].isin(wanted_L)].copy()

# Make sure numeric
for col in ["L", "N", "T", "E", "M"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df = df.dropna(subset=["L", "N", "T", "E", "M"])

print("\nRemaining rows after filtering:")
print(df.shape)

# -----------------------------
# Group by (L, T)
# -----------------------------
rows = []

grouped = df.groupby(["L", "T"])

for (L, T), g in grouped:
    N = g["N"].iloc[0]
    E = g["E"].to_numpy()
    M = g["M"].to_numpy()

    # Magnetization per spin (absolute, because that's what Part 2 asks for)
    m_abs_samples = np.abs(M) / N
    m_mean = np.mean(m_abs_samples)
    m_std = np.std(m_abs_samples, ddof=1)

    # Susceptibility per spin using SIGNED M
    chi = (np.mean(M**2) - np.mean(M)**2) / (N * T)

    # Heat capacity per spin
    Cv = (np.mean(E**2) - np.mean(E)**2) / (N * T**2)

    # Standard deviation error bars for E/N
    e_per_spin_samples = E / N
    e_mean = np.mean(e_per_spin_samples)
    e_std = np.std(e_per_spin_samples, ddof=1)

    # Bootstrap uncertainty for chi
    rng = np.random.default_rng(12345)
    chi_boot = []
    n = len(M)
    for _ in range(200):
        idx = rng.integers(0, n, n)
        Mb = M[idx]
        chi_b = (np.mean(Mb**2) - np.mean(Mb)**2) / (N * T)
        chi_boot.append(chi_b)
    chi_err = np.std(chi_boot, ddof=1)

    # Bootstrap uncertainty for Cv
    cv_boot = []
    for _ in range(200):
        idx = rng.integers(0, n, n)
        Eb = E[idx]
        cv_b = (np.mean(Eb**2) - np.mean(Eb)**2) / (N * T**2)
        cv_boot.append(cv_b)
    cv_err = np.std(cv_boot, ddof=1)

    rows.append({
        "L": L,
        "N": N,
        "T": T,
        "e_mean": e_mean,
        "e_std": e_std,
        "m_mean": m_mean,
        "m_std": m_std,
        "chi": chi,
        "chi_err": chi_err,
        "Cv": Cv,
        "Cv_err": cv_err,
        "count": len(g),
    })

summary = pd.DataFrame(rows).sort_values(["L", "T"])

print("\nGrouped summary:")
print(summary.head(20))

summary.to_csv(PROJECT_ROOT / "data" / "grouped_observables_summary.csv", index=False)
print("\nSaved grouped_observables_summary.csv")

# -----------------------------
# Plot: magnetization
# -----------------------------
plt.figure(figsize=(8, 6))
for L in wanted_L:
    sub = summary[summary["L"] == L]
    plt.errorbar(
        sub["T"], sub["m_mean"], yerr=sub["m_std"],
        fmt='o', capsize=3, label=f"L={L}"
    )
plt.xlabel("Temperature")
plt.ylabel("Absolute Magnetization per Spin")
plt.title("Absolute Magnetization per Spin vs Temperature")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(FIGURES / "magnetization_vs_temperature_fixed.png", dpi=200)
print("Saved magnetization_vs_temperature_fixed.png")

# -----------------------------
# Plot: susceptibility
# -----------------------------
plt.figure(figsize=(8, 6))
for L in wanted_L:
    sub = summary[summary["L"] == L]
    plt.errorbar(
        sub["T"], sub["chi"], yerr=sub["chi_err"],
        fmt='o', capsize=3, label=f"L={L}"
    )
plt.xlabel("Temperature")
plt.ylabel("Susceptibility per Spin")
plt.title("Magnetic Susceptibility per Spin vs Temperature")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(FIGURES / "susceptibility_vs_temperature_fixed.png", dpi=200)
print("Saved susceptibility_vs_temperature_fixed.png")

# -----------------------------
# Plot: heat capacity
# -----------------------------
plt.figure(figsize=(8, 6))
for L in wanted_L:
    sub = summary[summary["L"] == L]
    plt.errorbar(
        sub["T"], sub["Cv"], yerr=sub["Cv_err"],
        fmt='o', capsize=3, label=f"L={L}"
    )
plt.xlabel("Temperature")
plt.ylabel("Specific Heat per Spin")
plt.title("Specific Heat per Spin vs Temperature")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig(FIGURES / "heat_capacity_vs_temperature_fixed.png", dpi=200)
print("Saved heat_capacity_vs_temperature_fixed.png")

print("\nDone.")
