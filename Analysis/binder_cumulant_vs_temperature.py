from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
FIGURES = PROJECT_ROOT / "figures"
FIGURES.mkdir(exist_ok=True)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Load raw observables
df = pd.read_csv(PROJECT_ROOT / "data/Part4_Data/observables.csv")

print("Columns in file:")
print(df.columns.tolist())

# Magnetization per spin
df["m"] = df["M"] / df["N"]

def binder_from_block(m_vals):
    m2 = np.mean(m_vals**2)
    m4 = np.mean(m_vals**4)
    if m2 == 0:
        return np.nan
    return 1 - m4 / (3 * m2**2)

results = []
n_blocks_target = 10

for (L, T), sub in df.groupby(["L", "T"]):
    m_vals = sub["m"].to_numpy()
    n = len(m_vals)

    n_blocks = min(n_blocks_target, n)
    if n_blocks < 2:
        continue

    blocks = np.array_split(m_vals, n_blocks)
    u_blocks = np.array([binder_from_block(b) for b in blocks if len(b) > 0])
    u_blocks = u_blocks[~np.isnan(u_blocks)]

    if len(u_blocks) < 2:
        continue

    U_mean = np.mean(u_blocks)
    U_sem = np.std(u_blocks, ddof=1) / np.sqrt(len(u_blocks))

    results.append([L, T, U_mean, U_sem, len(u_blocks), n])

binder_df = pd.DataFrame(
    results,
    columns=["L", "T", "U4", "U4_sem", "n_blocks", "n_samples"]
)

print("\nFirst few Binder results with SEM:")
print(binder_df.head())

plt.figure(figsize=(8, 6))

for L in sorted(binder_df["L"].unique()):
    sub = binder_df[binder_df["L"] == L].sort_values("T")
    plt.errorbar(
        sub["T"],
        sub["U4"],
        yerr=sub["U4_sem"],
        fmt="o-",
        capsize=3,
        label=f"L = {L}"
    )

plt.axvline(2.269, linestyle="--", label=r"$T_c \approx 2.269$")
plt.xlabel("Temperature $T$")
plt.ylabel("Binder Cumulant $U_4$")
plt.title("Binder Cumulant vs Temperature")
plt.legend()
plt.grid(True)
plt.tight_layout()

plt.savefig(FIGURES / "binder_cumulant_with_errors.png", dpi=300)
print("Saved figure as binder_cumulant_with_errors.png")
plt.show()
