import matplotlib.pyplot as plt
import pandas as pd

# 1. Load data
df = pd.read_csv("plant_growth_measurements.csv")
df["date"] = pd.to_datetime(df["date"])

# 2. Calculate descriptive statistics grouped by date
stats = (
    df.groupby("date")["height_cm"]
    .agg(
        mean="mean",
        median="median",
        min="min",
        max="max",
        std="std",
    )
    .sort_index()
)

print(stats.round(2))

# 3. Plot line graph
fig, ax = plt.subplots(figsize=(9, 5))

series = [
    ("max", "Max (cm)", "o"),
    ("mean", "Mean (cm)", "s"),
    ("median", "Median (cm)", "^"),
    ("min", "Min (cm)", "v"),
    ("std", "Std Deviation (cm)", "d"),
]

for col, label, marker in series:
    ax.plot(stats.index, stats[col], marker=marker, linewidth=2, label=label)

ax.set_title("Plant Height Descriptive Statistics Over Time (SYNTHETIC Data)")
ax.set_xlabel("Measurement Date")
ax.set_ylabel("Height / Spread (cm)")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
plt.xticks(stats.index, [d.strftime("%Y-%m-%d") for d in stats.index])
plt.tight_layout()

plt.savefig("growth_stats_linegraph.png", dpi=150)
plt.show()
