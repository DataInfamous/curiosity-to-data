"""Generate the simulated study-hours data used in the DataInfamous Simpson's paradox video.

Made-up data. The design pins the three slopes shown in the video:
  within every class   +3.4 points per hour
  between classes      -5.0 points per hour
  pooled (everybody)   -3.8 points per hour
"""
import numpy as np
import pandas as pd

SEED = 2026
N_PER_CLASS = 15
WITHIN_SLOPE = 3.4
NOISE_SD = 2.5

# class name, average study hours, average exam score
CLASSES = [
    ("Intro", 2.4, 88.0),
    ("Core", 4.4, 79.0),
    ("Advanced", 6.4, 69.0),
    ("Honors", 8.4, 58.0),
]

# Pooled slope = (Vw * within + Vb * between) / (Vw + Vb), with Vb = 5 here.
# Solving for pooled = -3.8 gives a within-class variance of study hours of 5/6.
WITHIN_VAR_X = 5 / 6


def standardize(v, var):
    v = v - v.mean()
    return v * np.sqrt(var / v.var())


def main():
    rng = np.random.default_rng(SEED)
    rows = []
    for name, x_bar, y_bar in CLASSES:
        dx = standardize(rng.normal(size=N_PER_CLASS), WITHIN_VAR_X)
        # noise centered and made uncorrelated with dx, so the within slope is exactly 3.4
        e = rng.normal(size=N_PER_CLASS)
        e = e - e.mean()
        e = e - dx * (e @ dx) / (dx @ dx)
        e = e * NOISE_SD / e.std()
        for i in range(N_PER_CLASS):
            rows.append({
                "student_id": f"{name[:3].upper()}{i + 1:02d}",
                "course": name,
                "study_hours": round(x_bar + dx[i], 3),
                "exam_score": round(y_bar + WITHIN_SLOPE * dx[i] + e[i], 3),
            })
    df = pd.DataFrame(rows)
    df.to_csv("data/study_hours_simulated.csv", index=False)
    print(df.groupby("course", sort=False)[["study_hours", "exam_score"]].mean().round(2))
    print(f"\nwrote {len(df)} rows to data/study_hours_simulated.csv")


if __name__ == "__main__":
    main()
