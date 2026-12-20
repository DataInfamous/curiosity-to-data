"""Draw the two README figures from the simulated data. Run analysis.py first."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

INK, INK2, GRID, AXIS = "#191919", "#666666", "#e7e7e7", "#c2c2c2"
ACCENT = "#257de0"
# one-hue ordinal ramp: easier class = lighter, harder class = darker (validated, see README)
COURSE_COLORS = {"Intro": "#6aabf1", "Core": "#338ced", "Advanced": "#1b64be", "Honors": "#0e3d7e"}

plt.rcParams.update({
    "font.family": "sans-serif", "font.size": 11, "text.color": INK,
    "axes.edgecolor": AXIS, "axes.labelcolor": INK2, "xtick.color": INK2, "ytick.color": INK2,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.color": GRID, "grid.linewidth": 0.8, "axes.axisbelow": True,
})


def line(ax, x, slope, intercept, **kw):
    xs = np.array([x.min(), x.max()])
    ax.plot(xs, intercept + slope * xs, **kw)


def fig_paradox(df):
    fig, ax = plt.subplots(figsize=(8, 5.2), dpi=150)
    for course, g in df.groupby("course", sort=False):
        c = COURSE_COLORS[course]
        ax.scatter(g.study_hours, g.exam_score, s=46, color=c, edgecolor="white", linewidth=1.2, zorder=3)
        b, a = np.polyfit(g.study_hours, g.exam_score, 1)
        line(ax, g.study_hours, b, a, color=c, linewidth=2, zorder=2)
        ax.annotate(course, (g.study_hours.max(), a + b * g.study_hours.max()),
                    xytext=(6, 0), textcoords="offset points", va="center", color=INK, fontsize=10)
    b, a = np.polyfit(df.study_hours, df.exam_score, 1)
    line(ax, df.study_hours, b, a, color=INK2, linewidth=2, linestyle=(0, (5, 4)), zorder=1)
    ax.annotate(f"Pooled: {b:+.1f} pts/hr", (df.study_hours.min(), a + b * df.study_hours.min()),
                xytext=(0, 12), textcoords="offset points", color=INK2, fontsize=10)
    ax.text(0.99, 0.97, "Within every class: +3.4 pts/hr", transform=ax.transAxes,
            ha="right", va="top", color=INK, fontsize=10)
    ax.set_xlabel("Study hours per week")
    ax.set_ylabel("Exam score")
    ax.set_xlim(df.study_hours.min() - 0.5, df.study_hours.max() + 1.6)
    fig.suptitle("Pooled, the trend points down. Inside each class, it points up.",
                 x=0.06, ha="left", fontsize=13, color=INK)
    fig.text(0.06, 0.905, "Simulated data, 15 students per class. Darker = harder class.",
             ha="left", color=INK2, fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.9))
    fig.savefig("figures/simpsons_paradox.png")


def fig_small_sample(sims):
    fig, axes = plt.subplots(2, 1, figsize=(8, 5.6), dpi=150, sharex=True)
    bins = np.arange(-8, 9.01, 0.5)
    panels = [("random_intercept", "Basic mixed model (random intercept)"),
              ("wb_within", "Within-between split, within part")]
    for ax, (col, title) in zip(axes, panels):
        v = sims[col]
        ax.hist(v, bins=bins, color=ACCENT, edgecolor="white", linewidth=2)
        ax.axvline(0, color=AXIS, linewidth=1.5)
        ax.axvline(3.4, color=INK, linewidth=1.5, linestyle=(0, (4, 3)))
        ax.set_title(f"{title}: wrong sign in {(v < 0).mean():.0%} of samples",
                     loc="left", fontsize=11, color=INK)
        ax.set_ylabel("Samples")
    axes[0].annotate("True within slope +3.4", (3.4, axes[0].get_ylim()[1] * 0.92),
                     xytext=(6, 0), textcoords="offset points", color=INK, fontsize=10)
    axes[1].set_xlabel("Estimated study-hours slope (pts/hr)")
    fig.suptitle("With 3 students per class, the basic model sometimes flips the sign",
                 x=0.06, ha="left", fontsize=13, color=INK)
    fig.text(0.06, 0.915, f"{len(sims)} random samples of 3 students per class, drawn from the simulated data.",
             ha="left", color=INK2, fontsize=10)
    fig.tight_layout(rect=(0, 0, 1, 0.91))
    fig.savefig("figures/small_sample_check.png")


if __name__ == "__main__":
    fig_paradox(pd.read_csv("data/study_hours_simulated.csv"))
    fig_small_sample(pd.read_csv("data/small_sample_sims.csv"))
    print("wrote figures/simpsons_paradox.png and figures/small_sample_check.png")
