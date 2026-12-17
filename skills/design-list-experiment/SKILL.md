---
name: design-list-experiment
description: >-
  Use when a program needs the share of a group that does something people
  hide (missed doses, bribes, sex without a condom) and expects denial if
  asked directly: "nobody will admit that", "our self-reports look too good".
  Decides whether a list experiment is worth its cost in sample, then writes
  the two lists, the counting script, the direct question, and the checks. Do
  not use when a direct question would be answered honestly or the sample is
  a few hundred; use draft-survey-items. Not for what people think others do
  or approve of; use draft-norms-vignette.
license: CC-BY-4.0
metadata:
  title: Measure a sensitive behavior without asking directly
  type: atomic
  stage: measure
  version: "0.6.1"
  status: published
  reviewed_by: "Internal expert panel of The Agency Fund and Irrational Labs"
  authors: "Zezhen Wu, Magda Bober"
  org: TAF
  tested_in: beyond-western-differs
  tags: "list-experiment, survey-design, measurement, quantitative"
  consumes: "measurement-plan"
  produces: "survey-items"
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.6.1, last updated 17 December 2026.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

## What it does

Designs a survey question that estimates how common a hidden behavior is without any respondent admitting to it.

**What this adds:** decides go or no-go against published thresholds; picks control statements so few people can answer none or all; requires a practice list and a private way to count; fields the direct question alongside; and names the checks that show whether it worked.

In a list experiment, half the respondents say how many of a few harmless statements are true for them, not which; the other half get the same list plus the sensitive statement. The difference in average counts estimates the share for whom it is true.

## When to use it

### Use it when
- A program needs the share of a group that does something people hide, and direct questions look too good
- Someone says "nobody will admit that on a survey" or asks for an "item count" or "list experiment" question
- A team wants to know how much people under-report a sensitive outcome

### Do not use it when
- A plainly worded direct question would be answered honestly; use `draft-survey-items`
- The sample is a few hundred, or the estimate is needed for small subgroups: ask directly, in private; use `draft-survey-items`
- The question is what people think others do or approve of; use `draft-norms-vignette`
- The question is how many respondents are needed; use `estimate-sample-size`

## Before you start

Short replies, one question each, each under a `---` line and **Question** alone on its own line, with lettered choices where the answer is one of a few options. Start with the opening (see "Output template"). Do not ask anything the user has already answered.

1. **Required.** The behavior: who, what, over what period, and why people here would hide it.
2. **Required.** The respondents (schooling, language) and whether the survey is face to face, by phone, or self-completed.
3. **Required.** How many respondents are affordable, and whether the estimate is for everyone, for subgroups, or for comparing groups.
4. Optional. What direct questions have returned, and what the team believes the true figure is.

Before designing, play back what you took from the user or assumed (the behavior and period, the survey languages, how it is run) in up to three lines and ask "Did I get this right?". Never assume the survey languages. If 1 to 3 are missing, ask and stop. If 4 is missing, assume under-reporting below 10 percentage points, the usual finding.

## What it draws on

- Blair, G., Coppock, A., & Moor, M. (2020). When to worry about sensitivity bias: A social reference theory and evidence from 30 years of list experiments. *American Political Science Review*, 114(4), 1297–1315. https://doi.org/10.1017/S0003055420000374 Supports: the thresholds in step 1, and privacy as the first alternative.
- Blair, G., & Imai, K. (2012). Statistical analysis of list experiments. *Political Analysis*, 20(1), 47–77. https://doi.org/10.1093/pan/mpr048 Supports: the control statements and the checks in step 7.
- Kramon, E., & Weghorst, K. (2019). (Mis)measuring sensitive attitudes with the list experiment. *Public Opinion Quarterly*, 83(S1), 236–263. https://doi.org/10.1093/poq/nfz009 Supports: private counting, and checking that respondents can do the task.

**Where the evidence comes from:** A meta-analysis of 264 list experiments finds direct questions usually off by less than 10 percentage points; its 19 on vote buying are from developing countries. Field results disagree: more vote buying by list in Nicaragua and more partner violence in Nigeria, no difference in Peru, and worse than direct questions against known HIV status in South Africa. Check locally whether respondents can keep count in their head.

**Replication status:** Mixed. Two further meta-analyses find lists raise reported rates on average with wide variation; in Kenya, Cameroon, and Côte d'Ivoire many respondents did not follow the task.

## How to do it

1. **Decide go or no-go.** A list estimate is about 14 times as variable as a direct question. With 1,000 respondents it is the better estimate only if under-reporting exceeds about 5.5 percentage points; with 2,000, about 4. Telling two groups apart takes a gap near 20 points even with 2,000. If no-go, recommend a direct question asked in private or self-completed, and stop. A list may still be right where asking directly would endanger respondents.
2. **Write the sensitive statement:** one plain sentence about one behavior, over the same period as the direct question.
3. **Choose three or four control statements:** harmless, some true for few people and some for most, with one pair that rarely go together. A respondent for whom every statement is true, or only the sensitive one, has no cover and may lie.
4. **Assign respondents at random,** half to each list, by the survey software.
5. **Write the script:** the instruction ("tell me how many, not which"); a practice list; a private way to count, such as marks on a card the interviewer does not see; what the interviewer says when a respondent names a statement.
6. **Add the direct question** on the same behavior after the list, so the gap is measured, not assumed.
7. **Name the checks to run on the data:** the share of the short-list group counting none or all; the design-effect test (did adding the sensitive statement change answers to the others; in the R package `list`); the list estimate minus the direct one.
8. **Raise program changes as questions.** Anything the design needs that changes the program itself, such as pausing related messages before the survey, is the program owner's decision: ask it as a question with its trade-off, never state it as a design step.
9. **Fix the reporting rule before fielding:** which estimate is primary if the checks pass, and if they fail.

See `references/worked-example.md` for a complete run.

## Output template

**The opening:**

```
**Find out how common a hidden behavior is**
Some things people don't admit when asked directly, so a survey shows a number that is too low.
For example, if you ask "Did you skip a payment this month?", many say no even when they did.
A list experiment lets people answer honestly without anyone knowing their own answer, but it needs many more people than a direct question, so first we check it's worth it.
Here's how we'll get there together:
1. Understand the behavior and why people might hide it.
2. Check who you survey and how, so the design fits them.
3. Decide go or no-go: is a list experiment worth it at your sample size?
4. If yes, design it; if not, suggest a simpler way.
```

**The short answer** (give only this unless the user asks for more): go or no-go in plain words and why; the likeliest way it could fail here; a cheaper option to try first, if there is one; any program change it would need, as a question for the owner; and one next step. No statistical terms. Then: "That's done. Want the full design?"

**The full working**, on request:

```markdown
<Two or three plain sentences to the user: whether a list experiment is worth it at this sample and why, the likeliest way it could fail here, and that it gives a share for the whole group, never an answer for any one person.>

# List experiment design: <behavior>

**Behavior:** <who, what, over what period>
**Why people would hide it here:** <...>
**Respondents and how they are surveyed:** <who; schooling; language; face to face / phone / self-completed>
**Affordable sample:** <n>  **Estimate needed for:** <everyone / subgroups / comparing groups>

## Go or no-go
- **Plausible under-reporting:** <percentage points, and what that rests on>
- **What this sample can show:** <against the thresholds>
- **Decision:** <go / go on conditions / no-go: ask directly, in private>

## Statements
**Sensitive statement (long list only):** "<...>"
**Control statements, the harmless ones (both lists):**
1. "<...>" (expected to be true for <few / about half / most>)
2. "<...>" (<...>)
3. "<...>" (<...>)

**Why few respondents will count none or all:** <the rare statement, the common one, the pair that rarely go together>
**Order in the long list:** <...>

## Random assignment
<unit; how generated; what is recorded; what the interviewer sees>

## Script
- **Instruction as read:** "<...>"
- **Practice list:** <statements; what the interviewer checks>
- **Private way to count:** <...>
- **If a respondent names a statement:** <...>

## Direct question
"<...>" asked of <whom>, <where in the survey>

## Checks on the data
- **Short-list group counting none or all:** <the share that raises concern>
- **Design-effect test (did adding the sensitive statement change answers to the others?):** <how it is run>
- **List estimate minus direct estimate:** <with its confidence interval>

## Reporting rule
<which estimate is primary if the checks pass; if they fail>

## For the sample-size calculation
<expected share; spread of the short-list count; groups to compare>

## What to check before relying on this
- <the control statement most likely to be near-universal, rare, or sensitive here>
- <whether respondents in this mode can keep count>

## Where you could go from here
<One line saying the list experiment design is done.>
<Two or three next moves that fit what this run found, each with why it would help and when it fits. Candidates:
- `estimate-sample-size`, when the decision is go and the margin of the list estimate, or the sample it needs, has to be confirmed
- `draft-cognitive-interview-script`, when the counting task and the control statements should be tried with a few respondents before fielding
- `translate-survey-instrument`, when the statements and the script must be asked in another language
- `draft-survey-items`, when the decision is no-go and the direct question, asked in private, has to be written well
- records that show the behavior for some people (refill dates, clinic or payment logs), when a list estimate will need something to be read against
- an ethics reviewer, when the behavior is illegal or dangerous to disclose, or results will be reported for small areas>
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

- **A lower list estimate read as honesty.** In Kenya a list showed less support for political violence than the direct question did. An estimate below the direct one, or below zero, means the list failed.
- **Individual answers inferred.** The design gives a share for a group. Refuse to score, target, or follow up individuals from it.
- **Under-reporting borrowed from elsewhere.** Across 19 vote-buying studies the gap ran from 24 points of under-reporting to 5 points of over-reporting. A prior is a guess that the direct question tests.

## When to bring in a specialist

Tell the user to consult, before fielding:
- An ethics reviewer, when the behavior is illegal or dangerous to disclose even for a group (drug use, same-sex relations, opposition politics), or results will be reported for small areas: a group figure can be used against the group
- A survey statistician, when the list estimate is the main outcome of an evaluation or must be compared across arms or subgroups

Bring them: the statements, the plausible under-reporting, the sample, the mode, and the checks.
