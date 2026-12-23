# Episode 004: 98% Accurate, Catches Nobody (Class Imbalance)

**Research question:** When the outcome is rare, can a useless model beat a useful one on accuracy?

Companion code and data for the DataInfamous short video on class imbalance. Everything here uses **simulated (made-up) data**, so you can rerun every number yourself. This folder is the source of record for this episode's data and code.

**Idea credit:** This episode grew out of a TikTok carousel by @kertutenso on machine learning evaluation concepts, which used health examples like rare disease risk.

![Lazy model vs real model](figures/scorecards.png)

## The idea in one paragraph

Out of 1,000 patients, 20 have sepsis (2%). A "model" that says "no sepsis" to everyone is right about 980 people: **98% accurate**, and it catches **none** of the 20. A real model that flags 40 people catches 16 of the 20 but raises 24 false alarms, so its accuracy drops to **97.2%**. Lower accuracy, far more useful. When the thing you're predicting is rare, accuracy mostly measures how rare it is.

## The two scorecards

| Model | Flagged | Caught (of 20) | False alarms | Missed | Accuracy | Recall | Precision |
|---|---|---|---|---|---|---|---|
| Lazy: "no sepsis" for everyone | 0 | 0 | 0 | 20 | 98.0% | 0% | undefined (flags nobody) |
| Real model | 40 | 16 | 24 | 4 | 97.2% | 80% | 40% |

- **Recall** = caught / all real cases. Of the patients who were actually sick, how many did the model catch?
- **Precision** = right / all flagged. Of the patients the model flagged, how many were actually sick?

Which one matters more depends on the cost of each mistake. Missing a sepsis case is usually worse than a false alarm that leads to a follow-up check, so recall often matters most here. For rare outcomes, also look at F1 or PR-AUC instead of raw accuracy.

## Run it yourself

```bash
pip install -r requirements.txt
python make_data.py   # writes data/patients_simulated.csv
python analysis.py    # prints both scorecards, writes data/scorecards.csv
python figures.py     # redraws the figure
```

Expected output from `analysis.py`:

```
Prevalence: 2.0% (20 of 1000)

lazy model  accuracy 98.0%  recall 0%  precision undefined (flags nobody)
            caught 0 of 20, false alarms 0, missed 20
real model  accuracy 97.2%  recall 80%  precision 40%
            caught 16 of 20, false alarms 24, missed 4
```

## Files

| File | What it is |
|---|---|
| `data/patients_simulated.csv` | 1,000 simulated patients: `patient_id`, `has_sepsis`, `lazy_model_flag`, `real_model_flag` |
| `data/scorecards.csv` | Confusion-matrix counts and metrics for both models |
| `make_data.py` | Builds the cohort (seeded, so it's reproducible) |
| `analysis.py` | Scores both models |
| `figures.py` | Draws the figure above |

## Caveats

- The "real model" here isn't trained on anything. It's a set of flags built to hit 16 caught and 24 false alarms, to show how the metrics behave. It is not evidence about any real sepsis model.
- Accuracy, recall and precision can all look fine overall and still break down for a subgroup. Check them per group too.

AI assisted with the simulation code, documentation and presentation design. Every number above comes from running the scripts in this folder.

[Return to series](../../README.md)
