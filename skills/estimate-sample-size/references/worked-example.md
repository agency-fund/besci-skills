# Worked example: four versions of a weekly parenting message

A full run of the skill on a realistic case, showing the output it should produce. The case is illustrative, not a real program.

## The request

"We run a WhatsApp program that sends parents of young children a weekly play idea. We want to test three new versions of the weekly message against the current one, to see which gets more parents to reply. About 20% of parents reply within a week now; that's from our last three months of message logs. We think the new versions might add 1 or 2 replies per 100 parents, and a 2-point gain would be worth switching for. About 6,000 parents join each month, and we planned to run the test for one month, with each new parent assigned a version at random. We reach about 80,000 parents a year. Is one month enough? Our M&E lead will want to see how you got the numbers."

## The output

```markdown
A quick reality check on the size of the test. You expect the new messages to help a little: 1 or 2 more parents out of every 100 replying, and 2 would be worth switching for. Across your 80,000 parents a year, 2 in 100 is about 1,600 more parents replying, so it is a real gain. The catch is that small changes are hard to see. Reply rates go up and down from week to week by chance, so to be sure a change comes from the message, each version needs enough parents; seeing a change half as big takes about four times as many. With four versions, each gets about 1,500 parents in a month, which is only enough to spot a change of about 5 in 100. If the real change is 2 in 100, the test would show it about 1 time in 10. The rest of the time it would say "no clear difference", even though the message helped, and you might drop a version that works. A version that does come out ahead would probably look about twice as good as it really is.

---

# The workings: how big the sample must be for the weekly-message test

**Design:** parents randomized one by one; four arms (the current message and three new versions), equal sizes; each new version compared with the current one
**Change planned on:** 2 percentage points; the smallest change worth switching for, from the team, which expects 1 to 2

## Inputs
| Input | Value | Source |
|---|---|---|
| Alpha, two-sided (the accepted chance of a false alarm) | 0.05 for the whole test; 0.0167 per comparison, divided among 3 comparisons (Bonferroni) | Convention (assumption) |
| Power (the chance of detecting a true change of the planned size) | 0.80 | Convention (assumption) |
| Arms and comparisons | 4; each new version against the current one | The team's plan |
| Outcome, baseline | Yes-or-no: replied within a week; 20% | Last three months of message logs |
| People per group | Not applicable: parents are randomized one by one | The team's plan |
| ICC (how alike people in one group are) | Not applicable | |
| Take-up (treatment, control) | 1.0, 0 | Every parent receives the version assigned (assumption) |
| Attrition (people lost before measurement) | 0 | Replies come from the message logs (assumption) |
| Covariate R² (the share of variation a baseline measure explains) | 0 | No baseline measure used (assumption) |

## Calculation
- Script: `python3 scripts/power_calc.py --outcome binary --p0 0.20 --p1 0.22 --arms 4 --per-period 6000 --periods 1 --sensitivity --true-effect 0.01 --reach 80000`
- Sample per arm before adjustments: 8,682.8
- Multipliers: none apply; parents are randomized one by one, everyone assigned receives the message, no one is lost, and no baseline measure is used
- **Required:** 8,683 parents per version; 34,732 in all, about 5.8 months of new parents

## Smallest change the feasible sample can detect (minimum detectable effect)
1,500 parents per version: 4.9 percentage points (0.12 SD) in every comparison, against a planned change of 2; chance of showing the planned change (power) 0.15

## Options: fewer versions, a longer run, or more groups
| Versions | 1 month (6,000 parents) | 2 months (12,000) | 3 months (18,000) |
|---|---|---|---|
| 2 | 3.0 points | 2.1 points | 1.7 points |
| 3 | 4.0 points | 2.8 points | 2.3 points |
| 4 | 4.9 points | 3.4 points | 2.8 points |

## Sensitivity: how the answer moves with the guesses
Parents needed per version, by the change planned on:

| Change | 1.0 point | 1.5 points | 2.0 points | 3.0 points |
|---|---|---|---|---|
| Parents per version | 34,123 | 15,302 | 8,683 | 3,926 |

## How a significant result could mislead, when the expected change is below the detectable one
At a true change of 2 points: power 0.15; chance a significant result has the wrong sign (Type S) 0.001; a significant result would show about 2.2 times the real change (Type M, exaggeration). At 1 point: power 0.04; wrong sign 0.024; about 4.1 times the real change.

## Verdict
Cannot detect the planned change with the feasible sample, because four versions in one month give each version 1,500 parents, enough to detect 4.9 points in each comparison against a planned 2.

## What to check before relying on this
- The 20% baseline, from three months of logs: whether reply rates swing with school holidays or seasons, which would make a one-month comparison noisier.
- The 1-to-2-point expectation, which is the team's judgment. In BIT's experience, changes to a message seldom move behavior more than 2 to 3 points, so 2 is a plausible upper end, not a floor.

---

## Where you could go from here
That's the reality check.
- Test 2 versions instead of 4 for two months: the current message against the new one you believe in most. You could spot about 2 in 100, the change you said would be worth switching for, and the test would show a real 2-point gain about 8 times in 10.
- Keep all 4 versions and run for three months: you could spot about 3 in 100. That is still above the 1 to 2 you expect, so a real gain could be missed.
- Make the new versions bolder, so they could plausibly move replies by about 5 in 100, for example by changing what you ask parents to do rather than the wording. The one-month, four-version test could then see it.
- If you go ahead, `write-pre-analysis-plan` is where to fix, before the test starts, which comparison counts and how a winner will be declared.
I'd lean toward 2 versions for two months, because it is the only option here that can see the 2-point change you said would be worth switching for.
Which of these feels most doable for you? And is 2 in 100 really the smallest change that would make you switch, or would 1 be enough?
Questions you could ask next: "How would we pick the one new version to test?" · "Why does each version need so many parents?"
```
