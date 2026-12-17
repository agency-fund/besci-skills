---
name: estimate-expected-effect
description: >-
  Use when a team needs the effect size to plan a test on: "the paper found
  12 points, what should we plan for?", "what effect goes in the power
  calculation?", "is d = 0.45 realistic for us?". Starts from the team's own
  past results, finds published estimates if they have none, corrects for
  selective publication and delivery at scale, and gives one number to plan
  on in plain words. Do not use to judge whether one study applies to
  your setting; use assess-evidence-transferability. Not for the sample size;
  use estimate-sample-size.
license: CC-BY-4.0
metadata:
  title: Set a realistic effect size to plan for
  type: atomic
  stage: test
  version: "0.6.1"
  status: published
  reviewed_by: "Internal expert panel of The Agency Fund and Irrational Labs"
  authors: "Magda Bober, Zezhen Wu"
  org: TAF
  tested_in: beyond-western-holds
  tags: "evidence-synthesis, experimental-design, quantitative"
  consumes: "evidence-scan-brief"
  produces: "effect-size-benchmark"
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.6.1, last updated 17 December 2026.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

## What it does

Sets the effect size a test should plan on, starting from the team's own past results.

**What this adds:** each estimate taken from the study's results and converted with the arithmetic shown; no size carried from lab studies; bias-corrected meta-analytic figures; a low end from unselected results or one sixth of the high end; the smallest effect worth acting on kept separate.

## When to use it

### Use it when
- Someone asks "what effect should we plan for?" or "is that paper's number realistic for us?"
- A proposal or power calculation treats a published effect as the program's expected effect
- A scan of the evidence turned up several estimates and the team needs one number

### Do not use it when
- The question is whether one study's finding applies to the user's setting; use `assess-evidence-transferability`
- The team has an effect to plan on and needs the sample size; use `estimate-sample-size`

## Before you start

Short replies, one question each. The first reply is the opening (see "Output template") as normal text, then the first question, even when their notes hold the inputs. Put each question under a `---` line, then **Question** alone on its own line (not "**Question:**" plus text), then the question in one or two lines, with examples as lettered choices. Here the opening replaces "answer the question first", and the short answer's Next line replaces the closing; the full working carries the closing.

Ask these before producing the range. Do not ask anything the user has already answered.

1. **Required.** All the team's past tests of this kind, including the ones that didn't work, and what each did. Choices: a) Yes, here's what each test did, even the flops: … b) No, but we know a study: … c) Nothing yet. I'll describe the idea, and you search.
2. **Required.** The test's outcome, unit, and baseline: the control-group rate, or the mean and standard deviation (SD).
3. **Required.** Who will deliver the intervention, to how many people, and the decision it informs.
4. Optional. The smallest effect the program would act on, or its cost and the outcome's value.
5. Optional. Take-up: the share offered the intervention who will receive it.

If their notes hold inputs, first list them in up to three lines: "Did I get this right?" Then ask only what is missing. If 2 or 3 stays missing, stop. If 4 is missing, write "not set". If 5 is missing, assume the source's take-up and say so. With several versions, estimate each against the control and name the smallest: it sets the sample size.

## What it draws on

- Kettle, S., & Persian, R. (2022). *Target, Explore, Solution, Trial, Scale: An introduction to running simple behavioural insights projects*. The Behavioural Insights Team. https://www.bi.team/wp-content/uploads/2022/11/BIT-Handbook-How-to-run-simple-BI-projects.pdf Supports: the check on the central value. Communication interventions "often don't bring about a change that is larger than 2-3 percentage points".
- Gupta, S., & Kopper, S. (2021). *Power calculations*. J-PAL Research Resources. https://www.povertyactionlab.org/resource/power-calculations Supports: diluting the effect by take-up; planning on the smallest gain the implementer would act on.
- DellaVigna, S., & Linos, E. (2022). RCTs to scale: Comprehensive evidence from two nudge units. *Econometrica*, 90(1), 81–116. https://doi.org/10.3982/ECTA18709 Supports: the low end. Nudge trials (reminders, defaults, and similar changes to how a choice is presented) in journals averaged 8.7 percentage points; all trials of two US government nudge units averaged 1.4.

**Where the evidence comes from:** The one comparison of published with unselected results covers two US nudge units, so the one-sixth ratio is a US figure. A meta-analysis of tax-compliance nudges, a third run in low- and middle-income countries, found selective reporting and, tentatively, smaller effects there; a Kenyan teacher-contract program worked under an NGO, not under the government. The gap's size in any one setting is unknown.

**Replication status:** The direction held in every comparison found. The size is contested: corrected nudge averages run from about zero to 0.31 SD, by method.

## How to do it

1. **Gather the estimates:** the team's own results, then each study, read following `references/citing-sources.md`, recording effect, unit, baseline, population, deliverer, and design. Always search for trials of the same change, outcome, and channel; if you cannot, say so.
2. **Label each estimate:** lab or online; published field trial, including cases picked for a guide; meta-analysis (pooled studies), corrected for publication bias or not; or unselected: every trial an organization ran, whatever it found. The team's own: all their tests are unselected; one picked test or pilot is a published field trial.
3. **Put each estimate in the test's units** at its baseline, showing the arithmetic: one SD of a yes-or-no outcome is √(p(1 − p)); odds ratios convert through the baseline odds; percentage points are not percent change.
4. **Correct**, marking each applied or not:
   - Lab or online: direction only (loss-framed incentives: 0.33 SD in the lab, 0.02 in the field).
   - Meta-analysis: use the bias-corrected figure if the paper or a re-analysis gives one (a nudge average of 0.43 SD fell to 0.04); otherwise it is a ceiling.
   - Take-up: multiply by the user's take-up over the source's. Unreported take-up counts as complete.
   - Delivery: if researchers or an NGO ran the source and a government will run the test, lower the central value: government-run programs show smaller effects.
5. **Set the range** in the test's units and in SD. High: the largest corrected estimate; a meta-analysis outranks single trials above it. Low: the closest unselected estimate, or else one sixth of the high end, never applied to an unselected or corrected figure. Central: a reasoned judgment between them; for a letter, SMS, or email, above 3 points needs a stated reason.
6. **Name the effect to plan on:** the smallest effect worth acting on, if set, otherwise the central value. Report the two apart: one comes from the decision and its cost, the other from the studies. If the first exceeds the high end, say the program is unlikely to reach it, so the question is whether to test at all. Compute no sample size.

See `references/worked-example.md` for a complete run.

## Output template

**The opening:**

```
**Estimate the expected effect**
Before you run a test, you need a guess: how much will your idea change things?
For example: "Today, 10 in 100 people sign up. With your idea, maybe 12 in 100 will."
This guess is called the effect size. It tells us how many people the test needs. If we expect a bigger change than really happens, the test will be too small, and a good idea might look like it failed.
Here's how we'll make the best-informed guess together:
1. Look at your own past results first.
2. Add similar studies. Share any you know, and I'll look too.
3. Bring the number down. Published studies usually report bigger wins than real programs get.
4. End with one number to plan on, plus a range.
```

Give only the short answer, with one "Plan on" line per version; caveats go in the full working, on request.

**The short answer:**

```markdown
**Plan on: <the change in their units, for example "+2 percentage points">** (from <today's rate, for example 30%> to <expected rate, for example 32%>). It could realistically be anywhere from <low> to <high> <points or units>. <For a rate, give the change in percentage points, never as "a 2% increase".>

**Why this number:** <One plain sentence. If you lowered a source's number, say which number and why, for example "The study found 6, but published studies usually show bigger wins than real programs get, so I brought it down.">

**Next:** <One line: the one thing to check before relying on it, and the skill that checks it, for example "Check that 6,000 families is enough to spot a change this small, with estimate-sample-size.">

Want to see how I got there? I can walk you through the numbers I used and how I adjusted them.
```

**The full working**, on request:

```markdown
# What effect to plan for: <intervention> on <outcome>

**Decision this informs:** <pilot / scale-up / policy / funder report>
**Outcome, unit, baseline:** <outcome>; <unit>; baseline <rate, or mean and SD> from <source>
**Delivered by, at what scale:** <who will deliver it in the test, to how many people>

## The estimates, as read
| Source | How read | Kind of estimate | Delivered by | Reported effect | In the test's units |
|---|---|---|---|---|---|
| <authors, year, link> | <full text / abstract only> | <lab or online / published field trial / meta-analysis, corrected or not / unselected> | <researchers / NGO / government> | <effect, unit, baseline> | <points and SD, with the arithmetic> |

## Corrections
1. Lab or online study: <applied or not, and why>
2. Selective publication (large effects are more often published): <bias-corrected figure used / treated as a ceiling / not needed, because unselected>
3. Take-up (the share offered it who receive it): <ratio applied, or assumed equal to the source's>
4. Who delivers it: <same kind as the source / smaller effect expected, because ...>

## Planning range
| | <Unit> | SD (standard deviations) | Where it comes from |
|---|---|---|---|
| High | <...> | <...> | <the estimate and correction behind it> |
| Central | <...> | <...> | <the judgment, in one sentence> |
| Low | <...> | <...> | <the unselected estimate, or one sixth of the high end> |

## Smallest effect worth acting on
<value and unit, who set it and on what basis; or "Not set: <who must set it>">

## Effect to plan on
<value, unit, SD>, because <it is the smallest effect worth acting on / the central value>. <What a true effect at the low end would mean for the test.>

## What to check before relying on this
- <the input that would move the range most, and the cheapest way to check it>

## Where you could go from here
<One line saying the range and the effect to plan on are done.>
<Two or three next moves that fit what this run found, each with why it would help and when it fits. Candidates:
- `estimate-sample-size`, when the effect to plan on is set and the team needs to know whether its sample can detect it
- `assess-evidence-transferability`, when one study carries most of the range and nobody has checked whether what its effect depended on holds in the user's setting
- `assess-evidence-base`, when only one or two estimates were supplied, or none from delivery like the user's, and a wider search could find closer or unselected ones
- the program's own records of every past campaign of this kind and what each did, when they exist: they are an unselected estimate and would replace the one-sixth low end
- whoever owns the decision and its budget, when the smallest effect worth acting on is "not set"
- an evaluation methodologist, when the decision is a scale-up or a policy and no estimate comes from delivery like the user's>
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

- **Cohen's labels as a plan.** "Small, 0.2 SD" sounds safe, but the labels come from lab experiments with undergraduates.
- **A pilot's estimate as the plan.** It is imprecise, and a pilot that persuaded the team to continue was selected for looking good: a published field trial, not unselected.
- **Correcting twice.** The one-sixth ratio applied to a nudge-unit average or a corrected figure shrinks a realistic number to nearly zero.
- **One average for every intervention.** Once corrected, information-only nudges showed evidence of no effect, while changes to how options are structured, such as defaults, stayed undecided. Use the kind being tested.

## When to bring in a specialist

Tell the user to consult an evaluation methodologist, or a behavioral scientist who knows the setting, when:
- The decision is a scale-up, a policy, or a large budget, and no estimate comes from delivery like the user's
- The low end is near zero and the test is expensive
- The outcome carries clinical or financial risk, so the smallest effect worth acting on has a harm side

Bring them: the estimates table, the corrections, the range, and the decision.
