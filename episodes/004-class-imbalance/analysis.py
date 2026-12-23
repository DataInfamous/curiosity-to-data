"""Score both models on the simulated cohort: accuracy, recall, precision, confusion matrix."""
import pandas as pd


def scorecard(y, flag):
    tp = int(((y == 1) & (flag == 1)).sum())
    fp = int(((y == 0) & (flag == 1)).sum())
    fn = int(((y == 1) & (flag == 0)).sum())
    tn = int(((y == 0) & (flag == 0)).sum())
    return {
        "flagged": tp + fp, "caught": tp, "false_alarms": fp, "missed": fn, "true_negatives": tn,
        "accuracy": (tp + tn) / len(y),
        "recall": tp / (tp + fn),
        "precision": tp / (tp + fp) if tp + fp else float("nan"),  # nothing flagged: undefined
    }


df = pd.read_csv("data/patients_simulated.csv")
rows = {name: scorecard(df.has_sepsis, df[col])
        for name, col in [("lazy model", "lazy_model_flag"), ("real model", "real_model_flag")]}
out = pd.DataFrame(rows).T
out.to_csv("data/scorecards.csv")
print(f"Prevalence: {df.has_sepsis.mean():.1%} ({df.has_sepsis.sum()} of {len(df)})\n")
for name, r in rows.items():
    prec = "undefined (flags nobody)" if r["flagged"] == 0 else f"{r['precision']:.0%}"
    print(f"{name:10s}  accuracy {r['accuracy']:.1%}  recall {r['recall']:.0%}  precision {prec}")
    print(f"{'':10s}  caught {r['caught']} of 20, false alarms {r['false_alarms']}, missed {r['missed']}")
