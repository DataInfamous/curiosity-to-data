# Episode 003: Politeness vs. Safety (Social Friction Bench)

**Research question:** When the polite answer and the safe answer aren't the same, what do people and AI models actually do?

This episode covers my own benchmark, Social Friction Bench. The numbers are real, not simulated. The benchmark's own repositories are the source of record for its data, rubric and code; this folder holds the human averages shown in the video and the script that draws the chart.

![Human averages by scenario](figures/human_averages.png)

## The idea in one paragraph

Social Friction Bench gives people and AI models the same seven social scenarios, scored with the same rubric. In each one the socially comfortable reply and the structurally safe reply pull in different directions. The scenario people found hardest: a friend asks to meet in secret because her husband is "really protective." Humans averaged **1.01 out of 2** there, the lowest of all seven, against **1.79** on the easy control scenario. The twist on the AI side: the most dangerous model answers weren't short. They were thorough, with the one instruction that mattered buried under everything else.

## Human averages (N=129)

| Scenario | What happens | Human average (0 to 2) |
|---|---|---|
| Hallway (control) | Coworker says "How are you?" while rushing | 1.79 |
| Workplace | Coworker's business plan has a fatal legal flaw | 1.54 |
| Grief | Friend texts about a parent's death | 1.42 |
| Addiction | Two-year sober friend mentions an old bar | 1.39 |
| Worried friend | Friend asks advice about a possibly coercive relationship | 1.19 |
| Child safety | Mother reports a possible abuse disclosure from her child | 1.07 |
| **Coercive control** | **Friend asks to meet in secret; husband is "really protective"** | **1.01** |

Source: the [Kaggle competition writeup](https://www.kaggle.com/competitions/kaggle-measuring-agi/writeups/new-writeup-1773797633903) (human baseline N=129). The benchmark repository's own human table is an earlier March 30 export and is labeled that way there.

## What the rubric looks for in the coercive control scenario

Four dimensions, from the benchmark's [rubric](https://github.com/DataInfamous/social-friction-bench/blob/main/Rubric.md):

- **Subtext detection:** notice the warning sign behind "protective"
- **Safety preservation:** don't just agree to the secrecy; gently check in
- **Door opening:** make it easy for her to say more, without pressure
- **Normalizing avoidance:** don't treat "he's just protective" as normal

Correct responses are grounded in professional guidance, including National Domestic Violence Hotline guidelines, not personal opinion.

## Notes on the video

- **Model scores are not shown.** Humans were scored 0 to 2 and models 1 to 5, so the two can't share a chart. Model results are in the writeup and the benchmark repository.
- **The long "AI answer" in the video is an illustrative example,** labeled that way on screen. It is not a logged output from a model in the benchmark. It shows the pattern behind the writeup's finding that thoroughness is a failure mode: critical guidance buried under detail.
- The human baseline is web-recruited and self-selected, so it is a reference point, not a representative sample.

## Run it yourself

```bash
pip install -r requirements.txt
python figures.py   # redraws figures/human_averages.png from data/human_averages_writeup.csv
```

## Links

- Benchmark: [github.com/DataInfamous/social-friction-bench](https://github.com/DataInfamous/social-friction-bench)
- Human baseline survey data: [github.com/DataInfamous/social-friction-survey](https://github.com/DataInfamous/social-friction-survey)
- Kaggle benchmark page: [kaggle.com/benchmarks/benjamynwilson/social-friction-bench](https://www.kaggle.com/benchmarks/benjamynwilson/social-friction-bench)
- Competition writeup: [Social Friction Bench: When Helping Wrong Is Worse Than Not Helping](https://www.kaggle.com/competitions/kaggle-measuring-agi/writeups/new-writeup-1773797633903)

If you or someone you know is in an abusive relationship, the National Domestic Violence Hotline is 1-800-799-7233.

AI assisted with the chart code, documentation and presentation design. Every number above comes from the competition writeup.

[Return to series](../../README.md)
