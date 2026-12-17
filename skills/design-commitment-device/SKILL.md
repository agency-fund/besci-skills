---
name: design-commitment-device
description: >-
  Use when people intend a behavior, have the means, and give way at the moment
  of action ("I meant to save it but it was gone by evening"), and a team wants
  to offer a restriction people choose for themselves: a locked account, a
  deposit lost on failure, a public promise. Specifies the device, the cap on
  what anyone can lose, the offer, and the plan for people who commit and fail.
  Do not use when people get the option without choosing it; use
  select-default-option. Not for a reward or penalty the program sets; use
  design-incentive-scheme.
license: CC-BY-4.0
metadata:
  title: Help people tie their own hands against temptation
  type: atomic
  stage: design
  version: "0.5.1"
  status: published
  reviewed_by: "Internal expert panel of The Agency Fund and Irrational Labs"
  authors: "Zezhen Wu"
  org: TAF
  tested_in: beyond-western-differs
  tags: "commitment-devices, present-bias, savings"
  consumes: "barrier-diagnosis"
  produces: "intervention-draft"
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.5.1, last updated 17 December 2026.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

## What it does

Specifies a restriction on future choices that a person opts into to keep a plan they have made.

**What this adds:** stops if the barrier is not giving way at the moment of action; picks a soft or hard device by whether the goal can be checked and a loss afforded; caps what anyone can lose; requires a plan for people who commit and fail; and sets a failure rate that triggers review.

A commitment device is an arrangement a person chooses that makes a later change of mind costly: locked money, a deposit lost on failure, a public promise.

## When to use it

### Use it when
- A confirmed barrier is giving way at the moment of action: people intend the behavior, have the means, and say "I meant to save it but it was gone by evening"
- A team proposes a lock box, a locked savings account, a quit contract, or "a deposit they lose if they don't"
- People already hand cash to a treasurer to hold, and the team wants a formal version

### Do not use it when
- People would get the option without choosing it, as in automatic enrollment; use `select-default-option`
- The program sets or pays the stake (a reward, a fine); use `design-incentive-scheme`
- The plan is "when X happens, I will do Y" with nothing restricted; use `draft-implementation-intention-prompt`

## Before you start

Ask these before producing the design. Do not ask anything the user has already answered.

1. **Required.** The behavior (who, what, when) and the confirmed barrier, with the evidence that people intend it, have the means, and give way at the moment of action.
2. **Required.** Whether someone other than the person can check that the goal was met, and who would hold any money.
3. **Required.** The audience's income pattern: lean months, debts, what loss would cause hardship.
4. Optional. What people already do to bind themselves.

If 1 is missing, ask and stop. If the user cannot answer 2, specify a soft device. If the user cannot answer 3, specify no forfeit and make the income pattern the first open question.

## What it draws on

- Bryan, G., Karlan, D., & Nelson, S. (2010). Commitment devices. *Annual Review of Economics*, 2(1), 671–698. https://doi.org/10.1146/annurev.economics.102308.124324 Supports: the definition, and the choice between soft and hard in step 2.
- Abdul Latif Jameel Poverty Action Lab (2021). *Commitments to Save*. J-PAL Policy Bulletin. https://www.povertyactionlab.org/publication/commitments-save Supports: steps 4 and 5. A review of twelve randomized trials of 21 savings commitment products in seven countries in Africa and Asia.
- John, A. (2020). When commitment fails: Evidence from a field experiment. *Management Science*, 66(2), 503–529. https://doi.org/10.1287/mnsc.2018.3236 Supports: steps 4 and 6. Savers chose their own penalty for missed deposits; 55% defaulted and lost money.

**Where the evidence comes from:** Most field trials were run in low- and middle-income countries. Fourteen of the 21 savings products in the review raised balances at the bank offering them; contracts for doctor visits in India changed nothing, and many who paid for one lost the money. Check locally whether the holder of the money is trusted to return it and whether a lock would fall in a lean season.

**Replication status:** Mixed. Higher savings balances recur across trials, yet many who open a commitment account never use it, and where savers set their own penalty more than half paid it.

## How to do it

1. **Check that the barrier is giving way at the moment of action.** If people lack the money, the access, or the skill, say a commitment device is the wrong tool and stop.
2. **Choose soft or hard.** A soft device costs only regret or reputation on failure: a promise, a box the person can open. A hard device removes access or takes money. Choose hard only when someone else can check the goal and the person can afford the loss.
3. **Set the goal and the check:** a date or amount the person picks, and who verifies it.
4. **Set the stake and its cap.** The person chooses what to put up, within a range. Cap the most anyone can lose below what a household can spare in its leanest month. Send forfeited money away from the program, which must never gain when a person fails. Add an emergency release.
5. **Make the offer a choice:** separate from credit, wages, or any service the person cannot refuse. Expect many to decline.
6. **Plan for people who commit and fail:** what they lose, how they are told, and whether they may try again.
7. **Set the monitoring:** who takes up, the share of committers who fail or lose their stake above which the device is reviewed, and what is checked after it ends.
8. **Name the specialist** if the device holds or takes money or the behavior is clinical.
9. **State what the evidence supports:** the direction. Promise no effect size.

See `references/worked-example.md` for a complete run.

## Output template

```markdown
<Two or three plain sentences to the user: the device in a line (soft or hard, and what people put up), the most anyone can lose and why, and that many people will decline it and no effect is promised.>

# A commitment device for <the behavior, in a few words>

**Behavior:** <who, what, when>
**Confirmed barrier:** <the evidence that people intend it, have the means, and give way at the moment of action>
**What people already do to bind themselves:** <the informal practice; or "none known">

## The device
- **Soft or hard:** <soft: failing costs only regret or reputation / hard: it removes access or takes money>, because <whether the goal can be checked and a loss afforded>
- **Goal:** <the date or amount the person sets>
- **Checked by:** <who, how, at what cost; or "cannot be checked, so the device is soft">
- **What the person puts up:** <access, money, or reputation, and the range they choose within>
- **The most anyone can lose:** <the cap, and the lean-month fact it rests on>
- **Where forfeited money goes:** <not to the program; or "nothing is forfeited">
- **Emergency release:** <how a person gets out, and what it costs them>

## The offer
- **Who is offered it, and how:** <...>
- **How a person says no:** <...>
- **Kept separate from:** <credit, wages, or any service the person cannot refuse>

## People who commit and fail
- **What they lose:** <...>
- **How they are told, and whether they can try again:** <...>
- **Who is most likely to fail:** <...>

## Monitoring
- **Take-up:** <how it is counted, and who is expected to take up>
- **Review if the share of committers who fail or lose their stake exceeds:** <rate, and who reviews>
- **After the device ends:** <what is checked>

## Specialist review
<not needed / <who>, because the device holds or takes money, or the behavior is clinical>

## What the evidence supports
<the direction, and the nearest field evidence with where it was run; no effect size promised>

## What to check before relying on this
- <the assumption most likely to be wrong>

## Where you could go from here
<One line saying the device design is done, or, if the barrier is not giving way at the moment of action, why no device was designed.>
<Two or three next moves that fit what this run found, each with why it would help and when it fits. Candidates:
- `audit-intervention-ethics`, when the device locks or takes money, or a lender, employer, or other party with a hold over the audience would offer it
- `plan-prototype-test`, when nobody has seen how people react to the offer or the lock, for instance who else can see a locked balance
- `choose-delivery-moment`, when the offer should reach people at the moment money is in hand and that moment is not yet known
- `design-pilot-feasibility-study`, once the cap and the offer have been checked, to find out whether the provider can run it before any trial
- a financial consumer-protection specialist, when the device holds, locks, or forfeits money: required before any pilot
- a few people from the audience, when the cap rests on a short window of income data: their memory of the leanest weeks can move it>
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

- **Reading sign-ups as proof.** People sign contracts they cannot keep, out of optimism about their future selves. Judge the device by how committers fare.
- **Stricter taken for stronger.** In trials in Kenya and Uganda the looser version of a savings device was used more.
- **An average that hides the losers.** Average savings can rise while most committers pay a penalty. Report both.

## When to bring in a specialist

Tell the user to consult the relevant specialist before any pilot when:
- The device holds, locks, or forfeits money: a financial consumer-protection specialist sets the cap, confirms the holder is regulated, and checks the disclosure
- The behavior is clinical (smoking, alcohol, medication): a clinician chooses the test and what a person who fails is told
- A lender or employer would offer it: a lawyer checks that it cannot work as collateral or a wage deduction

Bring them: the specification, the cap with the income pattern behind it, and the plan for people who fail.
