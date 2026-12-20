"""Build the simulated 1,000-patient cohort for DataInfamous Episode 004 (made-up data).

20 patients have sepsis (2%). Two models score the same cohort:
  lazy model  predicts "no sepsis" for everyone
  real model  flags 40 patients: 16 true cases and 24 false alarms (misses 4)
"""
import numpy as np
import pandas as pd

SEED = 4
N, N_SEPSIS = 1000, 20
REAL_CAUGHT, REAL_FALSE_ALARMS = 16, 24

rng = np.random.default_rng(SEED)
has_sepsis = np.zeros(N, dtype=int)
sick = rng.choice(N, N_SEPSIS, replace=False)
has_sepsis[sick] = 1

real_flag = np.zeros(N, dtype=int)
real_flag[rng.choice(sick, REAL_CAUGHT, replace=False)] = 1
healthy = np.flatnonzero(has_sepsis == 0)
real_flag[rng.choice(healthy, REAL_FALSE_ALARMS, replace=False)] = 1

df = pd.DataFrame({
    "patient_id": [f"P{i + 1:04d}" for i in range(N)],
    "has_sepsis": has_sepsis,
    "lazy_model_flag": 0,
    "real_model_flag": real_flag,
})
df.to_csv("data/patients_simulated.csv", index=False)
print(f"wrote {len(df)} patients, {has_sepsis.sum()} with sepsis, real model flags {real_flag.sum()}")
