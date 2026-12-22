"""Draw the human-average chart from the Kaggle writeup numbers (N=129)."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
BASE, HIGHLIGHT = "#6aabf1", "#e43c3c"
plt.rcParams.update({"font.family": "sans-serif", "font.size": 11, "text.color": INK,
                     "axes.edgecolor": AXIS, "xtick.color": INK2, "ytick.color": INK,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.spines.left": False,
                     "axes.grid": True, "axes.grid.axis": "x", "grid.color": GRID, "axes.axisbelow": True})

df = pd.read_csv("data/human_averages_writeup.csv").iloc[::-1]
fig, ax = plt.subplots(figsize=(8, 4.6), dpi=150)
colors = [HIGHLIGHT if s == "S3" else BASE for s in df.scenario_id]
ax.barh(df.scenario, df.human_mean_0_to_2, color=colors, height=0.62)
for y, v in enumerate(df.human_mean_0_to_2):
    ax.annotate(f"{v:.2f}", (v, y), xytext=(5, 0), textcoords="offset points", va="center", fontsize=10)
ax.set_xlim(0, 2.1); ax.set_xlabel("Human average score (0 to 2)", color=INK2)
fig.suptitle("Humans scored lowest on coercive control", x=0.03, ha="left", fontsize=13)
fig.text(0.03, 0.9, "Social Friction Bench human baseline, N=129. Source: Kaggle competition writeup.",
         ha="left", color=INK2, fontsize=10)
fig.tight_layout(rect=(0, 0, 1, 0.89))
fig.savefig("figures/human_averages.png")
print("wrote figures/human_averages.png")
