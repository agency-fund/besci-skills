---
name: estimate-sample-size
description: >-
  Use when someone asks "how many people, villages, or clinics do we need?",
  "is 400 enough?", "can we test four versions?", or "what could we detect
  with the sample we have?", or when a funder wants a power calculation.
  Gathers the inputs in a short conversation, runs a script for two or more
  versions, and gives a short plain answer first, with the full calculation
  on request. Do not use to decide what effect to plan on; use
  estimate-expected-effect. Not for choosing the unit of randomization; use
  choose-trial-design.
license: CC-BY-4.0
metadata:
  title: Work out how big the sample must be
  type: atomic
  stage: test
  version: "0.8.1"
  status: published
  reviewed_by: "Internal expert panel of The Agency Fund and Irrational Labs"
  authors: "Magda Bober, Zezhen Wu"
  org: IL
  tested_in: not-applicable
  tags: "experimental-design, quantitative"
  consumes: "effect-size-benchmark, evaluation-design"
  produces: "power-calculation"
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.8.1, last updated 17 December 2026.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

## What it does

Works out how many people or groups a test needs, through a short conversation.

**What this adds:** one question at a time, with a suggested answer; a play-back check before calculating; every number from `scripts/power_calc.py`, for two or more versions; a short plain answer first, then options such as fewer versions or a longer run, with the full calculation on request; never raises the effect to fit the budget.

## When to use it

### Use it when
- Someone asks "how many people do we need?", "how many clinics or villages?", or "is our sample big enough?"
- A team plans to test several versions of a message or design
- A funder, ethics board, or registry asks for a power calculation
- The sample is fixed by budget and the team asks what it could detect

### Do not use it when
- The team has published estimates to turn into the change to plan on; use `estimate-expected-effect`
- The unit of randomization is still open ("people or villages?"); use `choose-trial-design`

## Before you start

Gather context as a conversation, not a form: many users have never done a power calculation.

**First, offer to look before you ask.** In one short message, before any question, offer to pull context from where their plan already lives, and name the places you can reach: for example, "Before I ask you anything, want me to look for your plan first? I can search your Slack, Google Drive, and our past chats, or you can paste a doc." Name only the tools you actually have; with none, ask them to paste. If they say yes, search, sum up what you found in two or three bullets, and ask only for what is still missing.

**Then say how it will go:** a few quick questions, one at a time; they can type or use dictation, which usually gives more detail.

**Then ask one question per message,** in this order, skipping anything the user or their documents already answered:

1. **Required.** What are you testing, and what result counts as success? (Infer yes-or-no vs measured; never ask "binary or continuous?")
2. **Required.** How often does that happen today? Offer an example ("about 12% of caregivers confirm care").
3. **Required.** What is the smallest change that would make you roll it out? With no number and no studies, set one together using `references/choosing-the-effect.md`.
4. **Required.** How many versions, counting the current one? Assume each is compared with the current one unless they say every pair matters.
5. **Required.** Who gets the versions: individuals, or groups such as clinics? If groups, how many people per group?
6. **Required.** How many can you reach: a total, or how many join each week or month and for how long?
7. Optional, as one question: "I'll assume everyone offered it gets it and nobody drops out. Roughly right?"

Give one plain sentence on why you ask each question. Accept "not sure": use the default, label it an assumption, move on. Never ask for an ICC (intracluster correlation); for groups, use the range 0.01 to 0.20.

If 1 to 3 or 5 stay missing, stop and say what is needed; without 4, assume two versions; if 6 is missing, mark the verdict "not assessed". Defaults: alpha 0.05 two-sided, power 0.80, full take-up, no attrition.

## What it draws on

- Gupta, S., & Kopper, S. (2021). *Power calculations*. J-PAL Research Resources. https://www.povertyactionlab.org/resource/power-calculations Supports: the script's formulas, including the design effect 1 + (m − 1) × ICC and dilution by take-up; with several arms, powering every comparison with the adjustment for multiple comparisons the analysis will use; the sensitivity table.
- Kettle, S., & Persian, R. (2022). *Target, Explore, Solution, Trial, Scale: An introduction to running simple behavioural insights projects*. The Behavioural Insights Team. https://www.bi.team/wp-content/uploads/2022/11/BIT-Handbook-How-to-run-simple-BI-projects.pdf Supports: running the calculation both ways; the options when the detectable effect is unrealistic; the realism check: communication interventions "often don't bring about a change that is larger than 2-3 percentage points".
- Gelman, A., & Carlin, J. (2014). Beyond power calculations. *Perspectives on Psychological Science*, 9(6), 641–651. https://doi.org/10.1177/1745691614551642 Supports: the Type S and Type M report.

**Where the evidence comes from:** The arithmetic makes no claim about how people behave; its inputs are local. One ICC compilation uses national samples of US schools; others, for school achievement in 15 sub-Saharan African countries and perinatal outcomes in India, Bangladesh, and Malawi, find the ICC varies with the outcome, its prevalence, and cluster size. The script's default ICC range, 0.01 to 0.20, comes from no compilation.

**Replication status:** Not applicable; the formulas are standard approximations, and the script's normal approximation understates the sample when groups are few.

## How to do it

1. **Gather the inputs** as in "Before you start", one question per message.
2. **Play them back before calculating,** as the small table in Part 0 of the template, one row per input, marking where each came from (you, a document, or my guess). Ask "Is that right? Tell me what to change." and wait: a table lets the user spot a wrong input in seconds.
3. **Run `python3 scripts/power_calc.py`;** never do the arithmetic yourself, including splitting a sample across versions. `--help` lists the flags by input. For several versions use `--arms` and `--comparisons control` or `all`; alpha is divided among the comparisons, so pass `--correction none` only if the team names one main comparison in advance, and say so. Use `--total-n` or `--per-period --periods` for the reach, `--reach` to state the change as people at scale, `--sensitivity` when an input is a guess. See `references/worked-example.md`.
4. **Give the short answer first** (Part 1), from the script's plain-words lines; explain any unavoidable term in the same sentence.
5. **If the sample is too small, say so kindly and plainly,** then offer the options from the script's options table (fewer versions, a longer run, bolder versions) and ask which feels doable. Never raise the planned effect to fit.
6. **Offer to go deeper** with the numbered menu, and show only what the user picks (Part 2).

## Output template

```markdown
<!-- Part 0: the play-back, before calculating -->
Here's what I understood:
| | What I have | Where it came from |
|---|---|---|
| What you're testing | <...> | <you / doc or Slack / my guess> |
| What counts as success | <...> | <...> |
| How often it happens today | <...> | <...> |
| Smallest change worth it | <...> | <...> |
| How many versions | <number, counting the current one> | <...> |
| Who gets each version | <people, or groups of about N> | <...> |
| How many you can reach | <...> | <...> |
| My assumptions | <everyone offered it gets it; nobody drops out> | my guess |
Is that right? Tell me what to change.

<!-- Part 1: the short answer, always shown -->
<Three to five plain sentences: how many people (or groups) per version and in total; whether the reach they have is enough; if not, how often the test would show a real change of the size expected ("about 4 times in 10") and that a version which comes out ahead would look better than it is; the one change that would help most.>

Want to go deeper? I can show you:
1. How I got the number (inputs, assumptions, and the calculation)
2. How the answer changes if my guesses are off
3. The smallest change your current reach could detect
4. Options: fewer versions, a longer run, or bolder versions
5. What could go wrong with a sample this size

<!-- Part 2: only the sections the user asks for -->
## How I got the number
| Input | Value | Where it comes from |
|---|---|---|
| <plain label, glossed> | <...> | <user / document / assumption> |
- Command: `python3 scripts/power_calc.py <arguments>`
- Before adjustments: <n> per version. Adjusted for <groups / take-up / drop-out / baseline measure>: <multipliers in words>
- **Needed:** <n per version>; <groups per version, if grouped>

## If my guesses are off
| How alike people in a group are (ICC) \ change you hope for | <...> | <...> |
|---|---|---|
| <...> | <people or groups per version> | <...> |

## What your current reach can detect
<reach>: a change of <value, unit>, against the <value> you planned on.

## Options: fewer versions or a longer run
| Versions | <reach ×1> | <×2> | <×3> |
|---|---|---|---|
| <...> | <smallest detectable change> | <...> | <...> |

## What could go wrong at this size
At a true change of <...>: chance of detecting it <...>; chance a significant result points the wrong way <...>; how much it would overstate the effect <...>

## Where you could go from here
<One line saying the calculation is done.>
<Two or three next moves that fit what this run found, each with why and when. Candidates:
- `estimate-expected-effect`, when the planned change is a published headline or a guess and the verdict hinges on it
- `choose-trial-design`, when the sample is too small and more, smaller groups are worth weighing
- `write-pre-analysis-plan`, when the sample is settled and the analysis should be fixed before data arrive
- `design-pilot-feasibility-study`, when take-up, drop-out, or today's rate is a guess a pilot could measure
- the program's own records or a baseline survey, when there is no local rate or ICC
- a statistician, when a condition under "When to bring in a specialist" holds>
Questions you could ask next: "<question>" · "<question>"
```

<!-- shared: template/shared/voice.md. Edit it there, then run scripts/check_sync.py --fix. -->
**How to talk with the user**

- If the user only wants information ("what is a nudge?"), answer it in a few plain sentences, then offer the run and say what it would add. A request for help the skill gives ("where do we start?", "can you help us choose?") starts the run.
- Start the run with the block labelled "The opening" in this skill's output template, if it has one. Otherwise write a short plain one: a bold title naming the run, one concrete example in everyday words, why it matters, and the steps, each with its reason. Name the idea before the term, and explain any term the user may not know.
- Then say what the run rests on, once, in three short sentences labelled "What this is based on:": the main source in "What it draws on", what it found in everyday words, and how settled the evidence is and where it comes from, as the two notes there say and never more strongly. Then give the skill's page, https://besci-skills.ai/skills/ followed by the skill's name, where the method and every source can be read. Then, on its own line, the version line from the top of this skill.
- Ask one question per reply. Put it under a line with `---`, then the bold word **Question** alone on its own line, then the question in one or two lines. Give lettered choices when the answer is one of a few options; for an open question, give one short example answer instead. If the user's message or notes already hold inputs, make the confirmation that reply's question: list them in up to three lines and ask "Did I get this right?". Then ask only what is still missing. If the user answers several questions at once, take it all and skip what they answered. Say why you ask only when the opening has not.
- Lead the output with what the user asked for, in plain words: the number, the message, the items, the plan. Add one line on the next step and why, then one line saying the run is done and offering the full working, such as "That's done. Want to see how I got there?" Keep tables, workings, caveats, and the template's full closing for when the user asks.
- Write numbers so they cannot be misread: a change in a rate in percentage points with the from and to rates ("+2 percentage points, from 30% to 32%"), never "a 2% increase".
- Talk with the person, not at them. Use their words for their program and the people in it, plain everyday words that read well in a second language, and say what you are unsure of. No praise, no filler.
- Say where each claim comes from: this skill's sources, your general knowledge, or nothing in the library. A number the sources do not give, such as how many interviews to run, is your judgment; say so, and why you chose it.
- When you give the full output, end it with the template's closing: two or three next moves that fit what this run found, each with its reason and when it fits, and one or two questions the user could ask next. Say which move you would lean toward and why; the user decides.
<!-- /shared -->

## Where it goes wrong

- **Asking everything at once.** Five technical questions read like a form; newcomers guess or give up.
- **Leading with the tables.** The full calculation is right but unread; it waits until asked for.
- **Counting people instead of groups.** Four clinics per version with 300 clients each is not a trial of 2,400 people; above an ICC of zero, the clinics set the power.
- **Treating the total as each comparison's sample.** Four versions split the people four ways.
- **A borrowed ICC used as fact.** One figure from another country or outcome, with no range, hides the input the answer moves most on.
- **Reading "powered" as "will find it".** At power 0.80, one test in five misses a true effect of the planned size, and in an underpowered test the significant results are the overstated ones.

## When to bring in a specialist

Tell the user to consult a statistician or an evaluation methodologist when:
- Fewer than 30 groups are feasible; with 10, the script understates the sample by about 30%
- The outcome is rare (baseline below 5% or above 95%), a count, or a time until an event
- The design is stepped-wedge or factorial, or has unequal arms or group sizes
- More than five versions are planned, where a larger shared control group may suit
- An ethics board or registry will review the calculation

Bring them: the inputs table, the script output, the sensitivity table, and the design.
