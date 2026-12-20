# Episode 002: More Studying, Worse Grades? (Simpson's Paradox)

**Research question:** Can a trend that holds inside every group reverse when the groups are combined, and does a mixed model reliably fix it?

Companion code and data for the DataInfamous short video on Simpson's paradox. Everything here uses **simulated (made-up) data** built to match the video, so you can rerun every number yourself. This folder is the source of record for this episode's data and code.

**Idea credit:** This episode was inspired by a LinkedIn post from Joachim Schork (Data Science Education & Consulting) sharing R code and commentary from Paul Julian on Simpson's paradox and mixed effects models. Their post showed how pooling flips the slope and how a mixed model recovers it. The catch that a basic mixed model can still slide back with small groups, and the within-between split, are my additions.

![Pooled vs within-class slopes](figures/simpsons_paradox.png)

## The idea in one paragraph

Pool every student together and draw one line, and more study hours seem to mean *lower* exam scores. Color the dots by class and the picture flips: inside every class, more studying means *higher* scores. The harder classes have students who study more and still score lower, so the downhill line comes from **which class you are in**, not from studying. That's Simpson's paradox: a trend that holds inside every group reverses when the groups are combined.

## The three slopes in the video

| Question | Model | Slope (pts per study hour) |
|---|---|---|
| Within groups: same class, more studying? | OLS with class fixed effects | **+3.4** |
| Between groups: harder class vs easier class? | OLS on the four class averages | **-5.0** |
| Everybody averaged together | Pooled OLS, one line | **-3.8** |

None of these is "the right answer" on its own. Each one answers a different question. Before you trust a trend, ask which question you're actually asking.

The pooled slope always lands between the other two. It's a weighted blend of them, weighted by how much study hours vary within classes versus between classes. In this data the class averages are spread far apart (2.4 to 8.4 hours), so the between-class slope dominates and pulls the pooled line negative.

## The mixed-model catch

The usual advice is "just use a mixed model." A basic random-intercept model gives each class its own baseline, and on the full data it works fine: **+3.35**.

But a basic random-intercept model assumes each class's baseline is unrelated to study hours. Here they are strongly related: the harder classes have lower baselines *and* more study hours. That's exactly what produces the paradox.

To see when this matters, `analysis.py` draws 500 random samples of just **3 students per class** and refits the models each time:

![Small-sample check](figures/small_sample_check.png)

| Model (3 students per class) | Median slope | Wrong sign |
|---|---|---|
| Basic mixed model (random intercept) | +2.91 | **13% of samples** |
| Within-between split, within part | +3.44 | **0% of samples** |

The wrong-sign samples are not a gentle drift. In most of them the model estimates **zero** difference between classes, which turns it into plain pooled OLS. In 50 of the 66 wrong-sign samples the estimate is within 0.003 of the pooled slope. With only four classes and three students each, the model doesn't have enough information to keep the classes apart.

`data/small_sample_example.csv` holds one of those samples. It's the -3.2 case shown in the video. On those same 12 students:

- Basic mixed model: **-3.22** (wrong sign)
- Within-between split: **+3.95** (right sign)

### The fix: split X into two parts

```
class_avg_hours      = the average study hours for the student's class
hours_from_class_avg = study_hours - class_avg_hours
```

Put both into the model. Now it reports two slopes instead of blending them into one:

- `hours_from_class_avg` gives the within-class effect (+3.4)
- `class_avg_hours` gives the between-class effect (-5.0)

This is called the **within-between** (or **Mundlak**) approach. It works because the within-class slope only uses differences *inside* each class, so class-level differences can't leak into it.

## Run it yourself

```bash
pip install -r requirements.txt
python make_data.py   # writes data/study_hours_simulated.csv
python analysis.py    # fits all models, runs the small-sample check (about 20 seconds)
python figures.py     # redraws both figures
```

Expected output from `analysis.py`:

```
Full data (15 students per class)
  pooled OLS              -3.80 pts/hr
  between classes         -5.00 pts/hr
  within classes (FE)     +3.40 pts/hr
  random intercept        +3.35 pts/hr
  within-between: within  +3.40 pts/hr, between -5.00 pts/hr

Small samples (3 students per class, 499 draws)
  random intercept: median +2.91, 5th-95th pct -4.43 to +4.82
  share of draws with the wrong (negative) sign: 13%
  example wrong-sign draw saved: random intercept -3.22, within-between within part +3.95
  within-between, within part: median +3.44, wrong sign 0%
```

One of the 500 draws fails to fit and is skipped, which is why the output says 499. The script prints a line when that happens.

## Files

| File | What it is |
|---|---|
| `data/study_hours_simulated.csv` | 60 simulated students: `student_id`, `course`, `study_hours`, `exam_score` |
| `data/small_sample_sims.csv` | Slope estimates from each small-sample draw |
| `data/small_sample_example.csv` | The 12-student sample behind the video's -3.2 example |
| `make_data.py` | Generates the simulated data (seeded, so it's reproducible) |
| `analysis.py` | Fits pooled, between, within, random-intercept, and within-between models |
| `figures.py` | Draws the two figures above |

## How the data was built

The data is designed so the three video slopes come out exactly:

- 4 classes, 15 students each. Average study hours per class: 2.4, 4.4, 6.4, 8.4. Average scores: 88, 79, 69, 58.
- Inside each class, score rises 3.4 points per extra hour, plus random noise (SD 2.5). The noise is adjusted so it's uncorrelated with study hours, which makes the within-class slope exactly +3.4.
- The spread of study hours inside each class is set so the pooled slope comes out exactly -3.8.

Because the data is built to hit these numbers, it shows *how* the paradox works. It is not evidence about real students.

## Caveats

- Which slope to report depends on your question and your causal story. Adjusting for a group variable is right when it's a confounder (it affects both X and Y) and wrong when it's a collider (X and Y both affect it).
- A mixed model gives effects *within* a group. If you need the population-average effect, marginal models like GEE are a better fit.
- OLS with group fixed effects gets the within slope right too. Mixed models aren't the only fix.

## Credit

Inspired by a LinkedIn post from Joachim Schork sharing R code and commentary from Paul Julian on Simpson's paradox and mixed effects models. The study-hours example, simulation, and small-sample check were built for this video.

AI assisted with the simulation code, documentation and presentation design. Every number above comes from running the scripts in this folder.

[Return to series](../../README.md)
