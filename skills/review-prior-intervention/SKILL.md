---
name: review-prior-intervention
description: >-
  Use when a team has a record of a program it already ran and must decide
  whether to retry it, change it, or drop the idea, or when someone says "we
  tried that and it didn't work" as if that settles it. Compares what was
  planned with what was delivered, checks the team's explanation against the
  data it collected, and judges whether the idea or its delivery failed, or
  whether the record cannot tell. Do not use to design the next attempt; use
  select-intervention-levers. Not for what others have tried elsewhere; use
  assess-evidence-base.
license: CC-BY-4.0
metadata:
  title: "Review a past program: bad idea or bad delivery?"
  type: atomic
  stage: analyze
  version: "0.5.1"
  status: published
  reviewed_by: "Internal expert panel of The Agency Fund and Irrational Labs"
  authors: "Joe Speed, Zezhen Wu"
  org: IL
  tested_in: not-applicable
  tags: "process-evaluation, implementation, post-mortem"
  consumes: "prior-intervention-record"
  produces: "intervention-post-mortem"
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.5.1, last updated 17 December 2026.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

## What it does

Judges whether a past program failed because of its idea or because of its delivery.

**What this adds:** checks delivery and whether people responded before judging the idea; labels every finding confirmed or inferred; tests the team's own explanation against its data and names an alternative the data does not rule out; asks whether a null result could rule out a useful effect; and gives one of four fixed classifications, including "cannot yet tell".

## When to use it

### Use it when
- A team has a record of a program it ran and must decide whether to retry it, change it, or drop the idea
- Someone says "we tried this before and it didn't work" as if that settles whether the idea is bad
- A funder asks why a pilot failed, and the answer so far is a story, not a reading of the data

### Do not use it when
- The team wants to design the next attempt; use `select-intervention-levers`
- The question is what others have tried elsewhere; use `assess-evidence-base`
- The team wants a plan for tracking delivery next time; use `design-fidelity-monitoring`

## Before you start

Ask these before producing the review. Do not ask anything the user has already answered.

1. **Required.** A written record of the program: what was planned, what the team believes happened, and why. Notes count; memory alone does not.
2. **Required.** What data was collected (delivery logs, attendance, outcomes, surveys), and whether each was tracked routinely or noticed in passing.
3. Optional. For a comparison with a control group, the estimate and its confidence interval.
4. Optional. The decision this review informs, and what a retry would cost.

If 1 is missing, ask the team to write down what it remembers, and stop. If 2 is missing, ask once; if there is no data, proceed and say at the top that the answer will almost certainly be "cannot yet tell". If 4 is missing, assume a retry is moderately costly.

## What it draws on

- Moore, G. F., Audrey, S., Barker, M., et al. (2015). Process evaluation of complex interventions: Medical Research Council guidance. *BMJ*, 350, h1258. https://doi.org/10.1136/bmj.h1258 Supports: the delivery dimensions, the response line (its "mechanisms of impact"), and that a program can fail through its design or its implementation.
- Durlak, J. A., & DuPre, E. P. (2008). Implementation matters: A review of research on the influence of implementation on program outcomes and the factors affecting implementation. *American Journal of Community Psychology*, 41(3–4), 327–350. https://doi.org/10.1007/s10464-008-9165-0 Supports: checking delivery first. In over 500 studies of prevention and promotion programs, the level of implementation affected outcomes.
- Kettle, S., & Persian, R. (2022). *Target, Explore, Solution, Trial, Scale: An introduction to running simple behavioural insights projects*. The Behavioural Insights Team. https://www.bi.team/wp-content/uploads/2022/11/BIT-Handbook-How-to-run-simple-BI-projects.pdf Supports: asking participants whether it reached them, the precision check on a null result, and the options the evidence leaves open.

**Where the evidence comes from:** The procedure makes no claim about how people behave. The MRC guidance and the BIT guide come from the United Kingdom; the review's abstract does not say where its studies were run. What is local is the record: who kept the logs, and whether anyone asked participants.

**Replication status:** Not applicable: this is a structured judgment, and no source tests whether two reviewers classify the same record alike.

## How to do it

1. **Condense the record** at the top.
2. **Write what was planned:** the target behavior, how the program was meant to change it, and the intended delivery.
3. **Write what was delivered:** fidelity (as designed?), dose (how much, against the plan?), reach (what share of the intended people?), and context (what changed around it?). Label each "confirmed by the record" or "inferred". The record's reason for a choice ("the hall was free only at 2pm") does not show the choice caused an outcome ("low attendance") unless the record connects them.
4. **Write whether people responded as planned:** did those reached open, understand, or use it? Without this, a flat outcome cannot separate an idea that failed from one nobody noticed.
5. **Record the outcome as observed**, with its strength: a routinely tracked measure outweighs an informal observation. For a comparison, say whether the confidence interval rules out an effect worth having; a wide interval around zero means the test was too small.
6. **Check the team's explanation.** Quote it, say whether the data supports it (yes, no, or partly, naming the data point), and name an alternative the data does not rule out.
7. **Classify:** implementation failure, idea failure, both, or cannot yet tell. Idea failure needs adequate delivery and response; a null result with thin delivery data is "cannot yet tell", however detailed the brief. An approximate figure ("roughly 15%") is enough to decide its own dimension. For idea failure, say whether the doubt is about the activity or the barrier it targeted.
8. **List what to address before any retry**, and the options the evidence leaves open. Do not redesign.

See `references/worked-example.md` for a complete run.

## Output template

```markdown
<Two or three plain sentences to the user: whether the idea or its delivery failed, or that the record cannot yet tell; the one finding that decided it; and whether the team's own explanation holds up.>

# Did <the program, in a few words> fail because of the idea or the delivery?

**The program, as you described it:** <verbatim or lightly cleaned account>

## What was planned
<target behavior; how the program was meant to change it; intended delivery>

## What was actually delivered
- **Fidelity: delivered as designed?** <yes, or how it diverged> **How we know:** <confirmed by the record / inferred>
- **Dose: how much, against the plan?** <...> **How we know:** <confirmed by the record / inferred>
- **Reach: what share of the intended people did it get to?** <...> **How we know:** <confirmed by the record / inferred>
- **Context: what changed around the program?** <no cause presented as confirmed unless the record connects it> **How we know:** <confirmed by the record / inferred>
- **Response: did the people reached open, understand, or use it?** <...; or "no data"> **How we know:** <confirmed by the record / inferred>

## What the outcome data show
<what was measured, and how strong it is: routinely tracked or noticed in passing; for a comparison, the estimate, its interval, and whether it rules out an effect worth having>

## Does the team's explanation hold up?
- **The team's explanation for the outcome:** <verbatim or closely paraphrased>
- **Does the collected data support it?** <yes / no / partly: the data point that does or does not>
- **Another explanation the data does not rule out:** <...>

## The idea or the delivery?
**Classification:** <implementation failure (the delivery fell short) / idea failure (delivered and received, and still did not work) / both / cannot yet tell>
<why, from the findings above; for idea failure, whether the doubt is about the activity or the barrier it targeted>

## What would need fixing before any retry
- <what this review found unaddressed, for whoever designs the next attempt>

**Options the evidence leaves open:** <any of: run it again as designed / run it with more people or in another population / change the design / try another approach to the same behavior / choose another behavior>

## Where you could go from here
<One line saying the review is done.>
<Two or three next moves that fit what this run found, each with why it would help and when it fits. Candidates:
- `design-fidelity-monitoring`, when delivery fell short or went untracked and a retry is planned
- `estimate-sample-size`, when the result was a null too imprecise to rule out a useful effect and a retry with a comparison group is being considered
- `decompose-comb-barriers`, when the doubt is about the barrier the program targeted, not the activity
- `select-intervention-levers`, when the classification is idea failure about the activity, the barrier itself is confirmed, and the team wants another way to address it
- `assess-evidence-base`, when the team wants to know whether the same idea has worked elsewhere before dropping it
- the delivery staff or a few participants, when the record says nothing about whether people received or used the program>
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

- **Praise taken as receipt.** Participants asked afterward may say they liked a message they never read. Ask what they did with it, and check it against the logs.
- **One review treated as universal.** A post-mortem speaks for the population, channel, and period it covered; a retry elsewhere needs its own check.
- **Drifting into redesign.** A brief that ends "here is what we should build instead" has become intervention design.

## When to bring in a specialist

Tell the user to consult an implementation or process evaluator, and where relevant an independent evaluator or a statistician, when:
- The record is thin on delivery and the retry would be large or costly
- The program involved harm (health, safety, financial loss), so attribution matters to participants
- The team's explanation is contested inside the organization or with a funder
- The past attempt was a formal evaluation and the question is whether its analysis was sound

Bring them: the record, the delivery logs and outcome data, and this brief.
