"""Draw the README figure: the two models side by side on accuracy, recall and precision."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
COLORS = {"lazy model": "#257de0", "real model": "#f47230"}  # default categorical slots 1 and 2

plt.rcParams.update({"font.family": "sans-serif", "font.size": 11, "text.color": INK,
                     "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "xtick.color": INK2,
                     "ytick.color": INK2, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.spines.left": False, "axes.grid": True, "axes.grid.axis": "y",
                     "grid.color": GRID, "axes.axisbelow": True})

sc = pd.read_csv("data/scorecards.csv", index_col=0)
metrics = ["accuracy", "recall", "precision"]
x = np.arange(len(metrics)); w = 0.36
fig, ax = plt.subplots(figsize=(8, 5), dpi=150)
for i, model in enumerate(sc.index):
    vals = sc.loc[model, metrics].astype(float).values * 100
    pos = x + (i - 0.5) * w
    ax.bar(pos, np.nan_to_num(vals), w - 0.03, color=COLORS[model], label=model.capitalize())
    for p, v in zip(pos, vals):
        label = "none flagged" if np.isnan(v) else f"{v:.1f}%" if v % 1 else f"{v:.0f}%"
        ax.annotate(label, (p, 0 if np.isnan(v) else v), xytext=(0, 4), textcoords="offset points",
                    ha="center", fontsize=10, color=INK)
ax.set_xticks(x, ["Accuracy", "Recall\n(sick patients caught)", "Precision\n(flags that were right)"])
ax.set_ylim(0, 110); ax.set_ylabel("Percent")
ax.legend(frameon=False, loc="upper right")
fig.suptitle("Almost the same accuracy. Completely different usefulness.", x=0.06, ha="left", fontsize=13)
fig.text(0.06, 0.9, "Simulated cohort: 1,000 patients, 20 with sepsis (2%).", ha="left", color=INK2, fontsize=10)
fig.tight_layout(rect=(0, 0, 1, 0.89))
fig.savefig("figures/scorecards.png")
print("wrote figures/scorecards.png")
