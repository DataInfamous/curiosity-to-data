"""Reproduce the slopes in the DataInfamous Simpson's paradox video.

Fits five models to the same simulated data and prints the study-hours slope from each:
  1. pooled OLS          one line through everybody
  2. between-class OLS   class averages only
  3. within-class OLS    class fixed effects (each class gets its own intercept)
  4. random intercept    basic mixed model
  5. within-between      mixed model with X split into class average + distance from it
Then runs the small-sample check: how a basic mixed model behaves with 3 students per class.
"""
import warnings

import numpy as np
import pandas as pd
import statsmodels.formula.api as smf

warnings.filterwarnings("ignore")  # statsmodels convergence chatter on tiny samples


def add_split(df):
    df = df.copy()
    df["class_avg_hours"] = df.groupby("course")["study_hours"].transform("mean")
    df["hours_from_class_avg"] = df["study_hours"] - df["class_avg_hours"]
    return df


def fit_all(df):
    df = add_split(df)
    means = df.groupby("course", as_index=False)[["study_hours", "exam_score"]].mean()
    out = {
        "pooled": smf.ols("exam_score ~ study_hours", df).fit().params["study_hours"],
        "between": smf.ols("exam_score ~ study_hours", means).fit().params["study_hours"],
        "within": smf.ols("exam_score ~ study_hours + C(course)", df).fit().params["study_hours"],
        "random_intercept": smf.mixedlm("exam_score ~ study_hours", df, groups="course")
        .fit(reml=True).params["study_hours"],
    }
    wb = smf.mixedlm("exam_score ~ hours_from_class_avg + class_avg_hours", df,
                     groups="course").fit(reml=True)
    out["wb_within"] = wb.params["hours_from_class_avg"]
    out["wb_between"] = wb.params["class_avg_hours"]
    return out


def main():
    df = pd.read_csv("data/study_hours_simulated.csv")
    r = fit_all(df)
    print("Full data (15 students per class)")
    print(f"  pooled OLS              {r['pooled']:+.2f} pts/hr")
    print(f"  between classes         {r['between']:+.2f} pts/hr")
    print(f"  within classes (FE)     {r['within']:+.2f} pts/hr")
    print(f"  random intercept        {r['random_intercept']:+.2f} pts/hr")
    print(f"  within-between: within  {r['wb_within']:+.2f} pts/hr, between {r['wb_between']:+.2f} pts/hr")

    # Small-sample check: draw 3 students per class many times
    rng = np.random.default_rng(7)
    rows = []
    for _ in range(500):
        idx = np.concatenate([rng.choice(g.index, 3, replace=False)
                              for _, g in df.groupby("course")])
        try:
            s = fit_all(df.loc[idx])
        except Exception as err:
            print("skipped draw:", err)
            continue
        s["student_ids"] = " ".join(df.loc[idx, "student_id"])
        rows.append(s)
    sims = pd.DataFrame(rows)
    sims.to_csv("data/small_sample_sims.csv", index=False)
    ri = sims["random_intercept"]
    print(f"\nSmall samples (3 students per class, {len(sims)} draws)")
    print(f"  random intercept: median {ri.median():+.2f}, "
          f"5th-95th pct {ri.quantile(.05):+.2f} to {ri.quantile(.95):+.2f}")
    print(f"  share of draws with the wrong (negative) sign: {(ri < 0).mean():.0%}")
    # Save one wrong-sign draw as a worked example (the video shows a -3.2 case)
    ex = sims.iloc[(sims["random_intercept"] + 3.2).abs().argmin()]
    df[df.student_id.isin(ex["student_ids"].split())].to_csv(
        "data/small_sample_example.csv", index=False)
    print(f"  example wrong-sign draw saved: random intercept {ex['random_intercept']:+.2f}, "
          f"within-between within part {ex['wb_within']:+.2f}")
    print(f"  within-between, within part: median {sims['wb_within'].median():+.2f}, "
          f"wrong sign {(sims['wb_within'] < 0).mean():.0%}")


if __name__ == "__main__":
    main()
