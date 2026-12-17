---
name: audit-process-friction
description: >-
  Use when people say they want to enroll, apply, register, or collect
  something and few finish, and the suspect is the process itself: forms,
  documents, trips, queues, fees, decisions. Also use when the proposed fix is
  "explain it more clearly". Logs every step from the user's side with its
  time, money, documents, and decisions, then ranks what the program can
  remove. Do not use when people do nothing at a single decision point; use
  select-default-option. Not for a behavior that is still vague; use
  define-key-behavior.
license: CC-BY-4.0
metadata:
  title: Count the hassle between intention and completion
  type: atomic
  stage: diagnose
  version: "0.6.1"
  status: published
  reviewed_by: "Internal expert panel of The Agency Fund and Irrational Labs"
  authors: "Zezhen Wu, Magda Bober"
  org: TAF
  tested_in: beyond-western-holds
  tags: "sludge, choice-architecture"
  consumes: "target-behavior-brief"
  produces: "barrier-diagnosis"
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.6.1, last updated 17 December 2026.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

## What it does

Counts what each step of a process costs a person, from the first chance to act through completion.

**What this adds:** logs every step from the user's side with its time, money, documents, and decisions; requires a written reason for each step that stays; writes "no data" where no count exists; ranks better information last among the changes; and never marks a step that protects the person as removable.

This is often called a sludge audit; sludge is friction that costs people time or money without good reason.

## When to use it

### Use it when
- People say they want to enroll, apply, or collect something, few finish, and nobody has gone through the process as a user would
- A team's proposed fix is clearer information or more awareness
- A service involves forms, documents, trips, queues, or fees, and someone asks "where are we losing people?"

### Do not use it when
- People want the option and do nothing at one decision point, with no steps in the way; use `select-default-option`
- The behavior is not yet stated as who does what, when; use `define-key-behavior`
- The friction is confirmed and the question is what to do; use `select-intervention-levers`

## Before you start

Short replies, one question each, each under a `---` line and **Question** alone on its own line, with lettered choices where the answer is one of a few options. Start with the opening (see "Output template").

1. **Required.** The behavior (who does what, when) and what counts as done. Ask this first, alone.
2. **Required.** The process as the team believes it runs, from the moment a person first could act to completion. Offer three ways in: a) walk me through it, one step at a time; b) paste or point me to a description; c) I'll describe it in one go (dictation works well). For a), ask "What does the person do first?", then "And then?", one step per reply, until done.
3. **Required.** How the steps were learned: someone went through them as a user, users were asked, or staff described them.
4. Optional. Counts: how many start, how many finish.
5. Optional. Who controls each step.

Before you audit, play the steps back as a short numbered list and ask: "Is this right? Anything missing or out of date?" Staff descriptions are often old or incomplete. If 1 or 2 is missing, ask and stop. If 3 is missing, assume staff described the process. If 5 is missing, assume the program controls only the steps it runs.

## What it draws on

- Sunstein, C. R. (2022). Sludge audits. *Behavioural Public Policy*, 6(4), 654–673. https://doi.org/10.1017/bpp.2019.32 Supports: the audit itself: institutions should catalogue what their frictions cost and decide which to reduce.
- The Behavioural Insights Team (2024). *EAST: Four simple ways to apply behavioural insights* (revised and updated edition). https://bi.team/wp-content/uploads/2014/04/BIT-EAST.pdf Supports: steps 2 and 3. Every extra step may lose people, and some friction, such as a cooling-off period, serves the person.
- Bettinger, E. P., Long, B. T., Oreopoulos, P., & Sanbonmatsu, L. (2012). The role of application assistance and information in college decisions: Results from the H&R Block FAFSA experiment. *The Quarterly Journal of Economics*, 127(3), 1205–1242. https://doi.org/10.1093/qje/qjs017 Supports: ranking information last. Help with a student-aid form raised college attendance; information without help did not.

**Where the evidence comes from:** Of 119 studies of administrative burden in one review, 82% were run in the United States, Europe, or Australia. In Morocco, households helped with the paperwork for a water connection took it up far more often, though help came with information; in Kenya, farmers bought fertilizer when it was delivered free just after harvest; in Indonesia a requirement to apply kept out the better-off more than the poor. Check locally which steps the law requires and whom each step turns away.

**Replication status:** Replicated in direction: across 51 field experiments on benefit take-up, help with the steps raised take-up more than information did. The audit as a method is untested.

## How to do it

1. **Fix the start and the end.** Start when the person first could act, not at the office door: the trip there is a step.
2. **Log every step from the user's side:** what the person does, the time with waiting, the money (fees, transport, lost earnings), the documents, the decision or fact demanded, and who controls it. Count trips, queues, and return visits; official flow charts leave them out. Mark each time "observed" or "estimate"; times from staff are estimates.
3. **Tag each step and write the reason.**
   - Keep: the law, safety, consent, or eligibility requires it, or it protects the person.
   - Remove: it duplicates another step or serves only the institution's convenience.
   - Move: staff could do it, or it could be pre-filled, joined to another step, or done where the person already is.
   - Check: nobody can give the reason. Name who can.
4. **Record how many people enter and leave a step only where counts exist.** Elsewhere write "no data"; an invented drop-off will be read as a measurement.
5. **Record who is lost,** where anyone knows: for example, people with no ID or no money for the fare.
6. **Order the changes.** Steps the program controls come before steps another institution controls; deleting and pre-filling before personal help; help before better information.
7. **Write the diagnosis:** where the friction sits, and whether that rests on observation, users' reports, or estimates.
8. **State the direction the evidence supports.** Promise no completion rate.
9. **Stop.** Do not redesign the service.

See `references/worked-example.md` for a complete run.

## Output template

**The opening:**

```
**Find where people get stuck**
Let's go through what a person has to do to finish, step by step, the way they experience it.
For example, "sign up at the clinic" might really mean: travel there, wait in a queue, show an ID, come back next week for a code.
Each step costs time, money, or effort, and people drop out at the costly ones, even when they want what's offered.
Here's how we'll get there together:
1. Agree what "finished" means, so we know where the process ends.
2. Walk through the steps with you, one at a time, and check I got them right.
3. Mark which steps can go, move, or must stay, and why.
4. Rank the changes, starting with the ones you control.
```

**The short answer** (give only this unless the user asks for more): the plain opening sentences of the full working below, the top three changes in order with who controls each, and one next step. Then: "That's done. Want the full step log?"

**The full working**, on request:

```markdown
<Two or three plain sentences to the user: what finishing costs one person, where the counts show people being lost, and which change heads the list. Say so if the times are estimates.>

# What it takes to <finish the process, in a few words>, step by step

**Behavior:** <who, what, when>
**Process audited:** <from the first moment the person could act to the completion point>
**How the steps were learned:** <walked as a user by <who> / users asked / described by staff>

## Step log

| # | Step, from the user's side | Time, with waiting | Money | Documents | Decision or fact demanded | Controlled by | Keep, remove, move, or check | Why | People in → out |
|---|---|---|---|---|---|---|---|---|---|
| 1 | <...> | <observed / estimate> | <...> | <...> | <...> | <program / partner / government> | <keep / remove / move / check> | <...> | <counts, or "no data"> |

**Total for one person:** <trips>, <hours>, <money>, <documents>, <decisions>
**Who is lost, where known:** <which people fail at which step; or "not known">

## Changes, in order
1. <step>: <delete / pre-fill / join to another step / move to staff / personal help / information>; controlled by <who>; aimed at <which loss>

## Steps kept
- <step>: <the law, safety, consent, or eligibility reason; who confirmed it>

## Diagnosis
<where the friction sits; resting on observation, users' reports, or estimates>

## What the evidence supports
<the direction, and the nearest study with where it was run; no completion rate promised>

## What to check before relying on this
- <the cell most likely to be wrong>
- <who must agree before a step changes>

## Where you could go from here
<One line saying the audit is done.>
<Two or three next moves that fit what this run found, each with why it would help and when it fits. Candidates:
- `select-intervention-levers`, when observation or users' reports have located the losses and the team wants to choose what kind of change fits them
- `select-default-option`, when most people are lost at one decision point, such as an opt-in, rather than across steps
- `design-reminder-schedule`, when people are lost between steps days apart that cannot be joined
- `decompose-comb-barriers`, when people are lost before the first step, so the process is not the main barrier
- going through the process as a user and timing each step, when the times are staff estimates
- the person who controls a step tagged "check" (a compliance officer, a partner), when a change waits on their answer>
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

- **Auditing the designed process.** Staff describe the process as designed, without the second trip, the photocopy shop, or the missing ID. Such an audit undercounts; say so in the diagnosis.
- **Friction that does a job.** In Indonesia a requirement to apply kept better-off households out of a cash transfer. Before a step goes, ask whom it turns away today.
- **Hours taken for the cause.** A long process does not show that length is why people stop. If people are lost before the first step, the barrier lies elsewhere.

## When to bring in a specialist

Tell the user to consult a specialist before proposing a change when:
- A step tagged "remove" or "move" belongs to a government or regulated process (identity, eligibility, bank customer checks): a legal or compliance officer confirms it can change
- The step is consent to treatment, data use, or a financial product: a safeguarding or ethics lead reviews it, and the audit keeps it until then
- The team wants a completion figure for a funder: an evaluator measures it

Bring them: the step log, the ordered changes, and any counts.
