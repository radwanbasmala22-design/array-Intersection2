import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("results/results.csv")
fig, axes = plt.subplots(1, 3, figsize=(11, 3.6), sharey=True)
for ax, case in zip(axes, ["ordinary", "duplicates", "disjoint"]):
    d = df[df["case"] == case]
    ax.plot(d.n, d.sort_ms, "o-", color="#B00020", label="Sort + Two Pointers")
    ax.plot(d.n, d.hash_ms, "s-", color="#0B3D91", label="Hashing")
    ax.set(xscale="log", yscale="log", title=case, xlabel="n = m")
    ax.grid(alpha=.3)
axes[0].set_ylabel("average ms (log)")
axes[0].legend()
fig.tight_layout()
fig.savefig("results/chart.png", dpi=200)
