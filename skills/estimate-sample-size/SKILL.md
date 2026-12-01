---
name: estimate-sample-size
description: >-
  Use when someone asks "how many people, villages, or clinics do we need?",
  "is 400 enough?", "can we test four versions?", or "what could we detect
  with the sample we have?", or when a funder wants a power calculation. Runs
  a script for the sample size or the smallest detectable change, for two or
  more versions, group randomization, take-up, and attrition, and says in
  plain words whether the test can see the change expected. Not for turning
  published estimates into the effect to plan on (estimate-expected-effect)
  or choosing the unit of randomization (choose-trial-design).
license: CC-BY-4.0
metadata:
  title: Work out how big the sample must be
  type: atomic
  stage: test
  version: "0.5.0"
  status: draft
  authors: "Zezhen Wu"
  org: TAF
  tested_in: not-applicable
  tags: "experimental-design, quantitative"
  consumes: "effect-size-benchmark, evaluation-design"
  produces: "power-calculation"
---

## What it does

Computes the sample a test needs to detect a planned effect, or the smallest effect a fixed sample can detect.

**What this adds:** every number from `scripts/power_calc.py`; a plain answer first, with how often the test would show the change expected and how much a winner would overstate it; tests of several versions; options such as fewer versions or a longer run; never a larger effect to fit the budget; the workings underneath.

## When to use it

### Use it when
- Someone asks "how many people do we need?", "how many clinics or villages?", or "is our sample big enough?"
- A team plans to test several versions of a message or design
- A funder, ethics board, or registry asks for a power calculation
- The sample is fixed and the team asks what it could detect

### Do not use it when
- The team has published estimates to turn into the effect to plan on; use `estimate-expected-effect`
- The unit of randomization is still open ("people or villages?"); use `choose-trial-design`

## Before you start

Ask these before the calculation, a few at a time. Do not ask anything the user has already answered.

1. **Required.** The change to plan on, with its unit, and whether it is the change expected or the smallest worth acting on. With no number and no studies, set one with the team using `references/choosing-the-effect.md`.
2. **Required.** The outcome's baseline: the rate for a yes-or-no outcome, or the mean and standard deviation (SD), with their source.
3. **Required.** The unit of randomization; for groups, the number measured per group and any intracluster correlation (ICC: how alike people in one group are).
4. **Required.** The feasible sample: a total, or how many join each week or month and for how long.
5. How many versions, counting the current one, and which comparisons matter: each against the current one, or every pair.
6. Optional. Take-up, attrition, a baseline measure's R², alpha and power if a protocol fixed them, and the number reached at scale.

If 1, 2, or 3 is missing, ask and stop; confirm a change the team sets before computing. Without 4, mark the verdict "not assessed"; without 5, assume two arms. For 6, assume full take-up, no attrition or covariates, alpha 0.05 two-sided, and power 0.80, labeled as assumptions.

## What it draws on

- Gupta, S., & Kopper, S. (2021). *Power calculations*. J-PAL Research Resources. https://www.povertyactionlab.org/resource/power-calculations Supports: the script's formulas, including the design effect 1 + (m − 1) × ICC and dilution by take-up; with several arms, powering every comparison with the adjustment for multiple comparisons the analysis will use.
- Kettle, S., & Persian, R. (2022). *Target, Explore, Solution, Trial, Scale: An introduction to running simple behavioural insights projects*. The Behavioural Insights Team. https://www.bi.team/wp-content/uploads/2022/11/BIT-Handbook-How-to-run-simple-BI-projects.pdf Supports: running the calculation both ways; the options when the detectable effect is unrealistic; the realism check: communication interventions "often don't bring about a change that is larger than 2-3 percentage points".
- Gelman, A., & Carlin, J. (2014). Beyond power calculations. *Perspectives on Psychological Science*, 9(6), 641–651. https://doi.org/10.1177/1745691614551642 Supports: how often a significant result from a small test points the wrong way (Type S) and how much it overstates the truth (Type M).

**Where the evidence comes from:** The arithmetic makes no claim about how people behave; its inputs are local. ICC compilations from US schools, school achievement in 15 sub-Saharan African countries, and perinatal outcomes in India, Bangladesh, and Malawi find the ICC varies with the outcome, its prevalence, and cluster size; the script's default range, 0.01 to 0.20, comes from none of them.

**Replication status:** Not applicable; the formulas are standard approximations, which understate the sample when groups are few.

## How to do it

1. **Fill the inputs table**, each value with its source, or labeled an assumption; a change set without studies is "the team's judgment".
2. **Run `python3 scripts/power_calc.py`**; `--help` lists its flags by input. Never do the arithmetic yourself, including splitting a sample across versions.
   - Several versions: `--arms`, counting the current one, and `--comparisons control` or `all`. Alpha is divided among the comparisons, since the more versions, the likelier one wins by chance; pass `--correction none` only if the team names one main comparison in advance, and say so.
   - `--sensitivity` when the ICC, take-up, or effect is a guess; `--true-effect`, positive, when the expected change differs from the planned one.
3. **Give the reality check first**, from the script's plain-words lines. Explain why small changes are hard to see; keep terms such as "power" and "Bonferroni" for the workings.
4. **Offer the choice and stop**: options priced in the same terms, and a question the team can answer. Never raise the effect to fit the sample. Rerun for their pick.
5. **Give the workings** when asked, or at once for a funder, ethics board, registry, or statistician.

See `references/worked-example.md` for a complete run.

## Output template

```markdown
<The reality check: a short paragraph to the team, in their words, with no statistical terms. If the test can see the change expected, say so in two sentences and skip the rest. Otherwise:
- the change they expect, as people out of 100 or in the outcome's own units, and what it would mean at scale
- what this test can reliably see, against the change expected
- how often the test would show a real change of the expected size ("about 4 times in 10"), and that otherwise it would say "no clear difference" even though the change helped, so a working idea could be dropped
- that a version which does come out ahead would probably look better than it really is, about <n> times its real size
- why small changes are hard to see, in one or two sentences: the outcome moves up and down by chance, so each version needs enough people to tell a real change from chance; seeing half the change takes about four times the people; with several versions, each gets only its share>

<The workings follow only when asked, or straight away when the calculation is for a funder, ethics board, registry, or statistician. Otherwise leave out everything from here to the closing, and offer it there.>

---

# The workings: how big the sample must be for <test>

**Design:** <individual or group randomized; number of arms; which comparisons; allocation>
**Change planned on:** <value, unit>; <expected / smallest worth acting on / the team's judgment>, from <source>

## Inputs
| Input | Value | Source |
|---|---|---|
| Alpha, two-sided (the accepted chance of a false alarm) | <0.05 for the whole test; <...> per comparison when divided among comparisons (Bonferroni)> | <convention / protocol> |
| Power (the chance of detecting a true change of the planned size) | <0.80> | <convention / protocol> |
| Arms and comparisons | <number; each against the current version / every pair> | <...> |
| Outcome, baseline | <yes-or-no, current rate / measured, mean and SD> | <...> |
| People per group | <...> | <...> |
| ICC (how alike people in one group are) | <value, or "no local estimate; range used"> | <...> |
| Take-up (treatment, control) | <...> | <...> |
| Attrition (people lost before measurement) | <...> | <...> |
| Covariate R² (the share of variation a baseline measure explains) | <...> | <...> |

## Calculation
- Script: `python3 scripts/power_calc.py <arguments>`
- Sample per arm before adjustments: <n>
- Multipliers, each also in words (half take-up means four times the sample): design effect for randomizing groups <...>; take-up ÷ <...>; attrition ÷ <...>; covariates × <...>
- **Required:** <n enrolled per arm>; <groups per arm, if grouped>; <total across arms, and time to enroll it>

## Smallest change the feasible sample can detect (minimum detectable effect)
<feasible sample per arm>: <value, unit> (<SD>) in every comparison, against a planned change of <...>; chance of showing the planned change (power) <...>

## Options: fewer versions, a longer run, or more groups
| Versions | <sample ×1> | <×2> | <×3> |
|---|---|---|---|
| <...> | <smallest detectable change> | <...> | <...> |

## Sensitivity: how the answer moves with the guesses
| ICC \ change | <...> | <...> | <...> | <...> |
|---|---|---|---|---|
| <...> | <groups or people per arm> | <...> | <...> | <...> |

## How a significant result could mislead, when the expected change is below the detectable one
At a true change of <...>: power <...>; chance a significant result has the wrong sign (Type S) <...>; how many times its real size a significant result would show (Type M, exaggeration) <...>

## Verdict
<Can / Cannot> detect the planned change with the feasible sample, because <...>.

## What to check before relying on this
- <the ICC source, or that none exists>
- <the baseline or SD source>
- <the take-up and attrition assumptions>

---

## Where you could go from here
<One line saying the reality check is done.>
<Two to four options, each with what it buys in the same plain terms as the reality check, taken from the script's options table, such as "test 2 versions instead of 4 for two months: you could spot about 2 in 100". Draw from: fewer versions; a longer run or more groups; bolder versions, saying how big a change they would need to make; a baseline measure; higher take-up; or not testing yet. Never a larger assumed change. Where they fit, add moves beyond the test itself:
- `estimate-expected-effect`, when the change planned on is a published headline and the verdict hinges on it
- `choose-trial-design`, when the verdict is "cannot detect" and a different unit, such as more and smaller groups, is worth weighing
- `write-pre-analysis-plan`, when the sample is settled and the comparisons, and any covariate counted on here, should be fixed before the data arrive
- `design-pilot-feasibility-study`, when take-up, attrition, or the baseline is a guess that a pilot could measure first
- a baseline survey or the program's own records, when there is no local ICC or baseline and the answer moves most on it
- a statistician, when a condition under "When to bring in a specialist" holds>
<Which option you would lean toward, and why.>
<A question the team can answer from what they know, such as "Which of these feels most doable for you?" or "What is the smallest change that would make you switch?">
Questions you could ask next: "<Walk me through one of the options>" · "<How did you get these numbers?, when the workings were left out>"
```

<!-- shared: template/shared/voice.md. Edit it there, then run scripts/check_sync.py --fix. -->
**How to talk with the user**

- If the user asked a question rather than asked for this skill's output, answer the question first, in a few plain sentences. Then offer the run and say what it would add.
- Mark the run. When it starts, say so in one line: the skill, and what it will produce. When the output is done, say the run is finished. The user should always know when the library's method is in force.
- Say what the run rests on, once, as it starts and before the first question. In two or three plain sentences: the main source in "What it draws on", why the method helps and what its result is for, and how settled the evidence is and where it comes from, as the two notes there say and never more strongly. Then give the skill's page, https://besci-skills.vercel.app/skills/ followed by the skill's name, where the method and every source can be read.
- Talk with the person, not at them. Use their words for their program and the people in it, say why you ask each question, and say what you are unsure of. No praise, no filler.
- Say where each claim comes from: this skill's sources, your general knowledge, or nothing in the library. A number the sources do not give, such as how many interviews to run, is your judgment; say so, and why you chose it.
- End with the template's closing: two or three next moves that fit what this run found, each with its reason and when it fits, and one or two questions the user could ask next. Say which move you would lean toward and why; the user decides.
<!-- /shared -->

## Where it goes wrong

- **Leading with numbers.** "Power 0.22" and a table first hide whether the test can see the change expected.
- **Counting people instead of groups.** Four clinics per arm with 300 clients each is not a trial of 2,400 people; above an ICC of zero, the clinics set the power.
- **Treating the total as each comparison's sample.** Four versions split the people four ways.
- **Reading "powered" as "will find it".** At power 0.80, one test in five misses a true effect of the planned size, and in a small test the significant results are the overstated ones.

## When to bring in a specialist

Tell the user to consult a statistician or an evaluation methodologist when:
- Fewer than 30 groups are feasible; with 10, the script understates the sample by about 30%
- The outcome is rare (baseline below 5% or above 95%), a count, or a time until an event
- The design is stepped-wedge or factorial, or has unequal arms or group sizes
- More than five versions are planned, where a larger shared control group may suit
- An ethics board or registry will review the calculation

Bring them: the inputs table, the script output, the sensitivity table, and the design.
