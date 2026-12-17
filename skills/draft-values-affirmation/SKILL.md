---
name: draft-values-affirmation
description: >-
  Use when people feel judged at a known moment, about money, school results,
  or a health condition, and a team wants a short exercise beforehand:
  "something to help people feel less judged before we ask them to do Y".
  Drafts a values-affirmation exercise: a local list of values, the choice,
  the writing prompt, the delivery rules. Do not use when the barrier is cost,
  access, or a process that exposes people; use select-intervention-levers.
  Not when nobody has named what people feel judged about; use
  identify-wise-intervention-target.
license: CC-BY-4.0
metadata:
  title: Write an exercise to help people feel less judged
  type: atomic
  stage: design
  version: "0.5.1"
  status: published
  reviewed_by: "Internal expert panel of The Agency Fund and Irrational Labs"
  authors: "Joe Speed, Zezhen Wu"
  org: IL
  tested_in: beyond-western-differs
  tags: "self-affirmation, wise-interventions"
  consumes: "wise-intervention-target"
  produces: "intervention-draft"
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.5.1, last updated 17 December 2026.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

## What it does

Drafts a values-affirmation exercise, a short writing task about a personally important value, for one audience facing one moment of judgment.

**What this adds:** stops if the barrier is practical or the setting offers nothing to gain; builds the value list for this audience without the domain under threat, and labels an unconfirmed list a guess; keeps the tested form of a list, a choice, and writing about the chosen value; and fixes delivery as private, before the moment, and never announced as help.

The exercise is Cohen and Sherman's self-affirmation, one of Walton and Wilson's wise interventions: short exercises that change how people interpret their situation.

## When to use it

### Use it when
- People feel judged at a known moment (about money, school results, a health condition), and defensiveness keeps them from what the program offers
- Someone asks for "something to help people feel less judged about X before we ask them to do Y"
- A team is about to copy a published US value list

### Do not use it when
- The barrier is cost, access, or a process that exposes people (a visible queue, a public list); use `select-intervention-levers`
- Nobody has established what people feel judged about; use `identify-wise-intervention-target`

## Before you start

Ask these before producing the exercise, unless already answered.

1. **Required.** Who the people are and what they feel judged about, in their words.
2. **Required.** The moment the judgment is felt, and how the exercise can be given before it: written or spoken, in private or not.
3. **Required.** What people gain once they engage, and any practical barrier that keeps them away.
4. Optional. Which values matter here, from someone of the group.

If 1 or 2 is missing, ask and stop. If 3 is unknown, mark the check "not verified" and the exercise "not for use". If 4 is missing, adapt the list by best guess and label it "unconfirmed".

## What it draws on

- Cohen, G. L., & Sherman, D. K. (2014). The psychology of change: Self-affirmation and social psychological intervention. *Annual Review of Psychology*, 65, 333–371. https://doi.org/10.1146/annurev-psych-010213-115137 Supports: the mechanism. Writing about core values widens people's view of themselves, so a threat says less about their worth.
- Wu, Z., Spreckelsen, T. F., & Cohen, G. L. (2021). A meta-analysis of the effect of values affirmation on academic achievement. *Journal of Social Issues*, 77(3), 702–750. https://doi.org/10.1111/josi.12415 Supports: steps 2 to 6. Across 58 classroom studies, students under threat gained slightly (g = 0.15) and others not at all.
- Hanselman, P., Rozek, C. S., Grigg, J., & Borman, G. D. (2017). New evidence on self-affirmation effects and theorized sources of heterogeneity from large-scale replications. *Journal of Educational Psychology*, 109(3), 405–424. https://doi.org/10.1037/edu0000141 Supports: step 7. A replication where the exercise had worked before found no effect.

**Where the evidence comes from:** All but 9 of the 58 classroom studies were run in the United States. Elsewhere the exercise raised test scores for rural-registered students in one school in China, had no effect on HIV testing among sex workers in Senegal, and, in a bundle of three exercises, changed no target outcome in Kenya. Check locally which values people hold and whether privacy is possible.

**Replication status:** Mixed. A meta-analysis finds a small average benefit for people under threat; a large school replication found none.

## How to do it

1. **Restate the people, the threat, and the moment**, close to their words.
2. **Check the setting, as a gate.** If cost, access, or exposure by design keeps people away, say the exercise will not change that, and stop. Write what people gain once they engage: in schools the exercise helped where resources to improve were present, not where they were scarce.
3. **Build the value list:** eight to twelve values that matter to this group, including values held with family or community. Do not copy a US list. Leave out the domain under threat (money, if the shame is about money) and any value that could carry the stigma, such as faith where the stigma is moral. Without input from someone of the group, label the list "unconfirmed".
4. **Write the selection prompt:** the value most important to you, not the one you think you should choose.
5. **Write the two-part prompt:** why this value matters to you, then a specific time it mattered. Add nothing; studies that changed the tested materials found smaller effects. Weak readers tell it to a facilitator in private.
6. **Write the delivery notes:** before the moment, since an affirmation that follows a defensive reaction comes too late; in private, ungraded, unread by staff; as an ordinary activity, never announced as help, which marks people as needing it; about 15 minutes; repeated only before a later stressful moment.
7. **Write the two cautions:** what the exercise does not fix, and what trials found, with no effect size promised.

See `references/worked-example.md` for a complete run.

## Output template

```markdown
<Two or three plain sentences to the user: whether the setting gives the exercise something to work with; if it does, when and how people do the exercise; and whether someone from the group still has to confirm the value list.>

# Values affirmation for <the people, in a few words>: a short private writing exercise

**Who, and what they feel judged about:** <who; what they feel judged about, close to their words>
**The moment:** <when the judgment is felt>

## Does the setting give the exercise something to work with?
- **Practical barrier:** <cost, access, exposure by design; or none found>
- **What people gain once they engage:** <facts, with their source>
- **Verdict:** <yes / no: what must change first, and no exercise follows / not verified: not for use>

## Value list
<confirmed by whom; or "unconfirmed: confirm with someone from the group before use">
- <value>
- <...>

**Left out, and why:** <the domain under threat; any value that could carry the stigma>

## Selection prompt
"<choose the value most important to you, not the one you think you should choose>"

## Writing prompt (both parts)
1. "<why this value matters to you>"
2. "<a specific time it mattered>"

**Spoken version:** <how it is done in private; or "not needed">

## Delivery notes
- **When:** <before which moment>
- **Privacy:** <who sees the writing, and what happens to it>
- **How it is introduced:** <as an ordinary activity; the words used>
- **Length:** <about 15 minutes>
- **Repeats:** <none; or before which later moment>

## What this exercise does not fix
<the practical, design, or community barrier, named>

## What trials found, and what is unconfirmed here
<what trials found and where; what differs about this group or setting; no effect size promised>

## Where you could go from here
<One line saying the exercise is done, or that the setting check stopped it.>
<Two or three next moves that fit what this run found, each with why it would help and when it fits. Candidates:
- `plan-prototype-test`, when the value list and the introduction should be tried with a few people from the group before use
- `audit-intervention-ethics`, when the person giving the exercise has a hold over the group, or staff could see what people write
- `select-intervention-levers`, when the setting check found that cost, access, or exposure keeps people away, so the fix lies there
- `design-pilot-feasibility-study`, when the exercise is ready and the question is whether staff can give it privately, before the moment, at every site
- a few people from the group, when the value list is unconfirmed>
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

- **Used in place of a fix.** It costs nothing, so it gets offered where the fix is a private waiting room or a fee waiver.
- **Positive self-talk.** "Affirmation" is often taken to mean repeating "I am capable", a different exercise that nothing here supports.
- **Made public.** Sharing values aloud, or staff collecting the writing, turns a private act into a performance before the people who judge.
- **One pilot read as the verdict.** Results differed between two cohorts in the same schools; one null or one gain settles nothing.

## When to bring in a specialist

Tell the user to consult a clinical psychologist, a counselor, or a safeguarding lead when:
- The stigma is clinical or carries acute risk (mental illness, HIV status, violence): the writing can surface distress, so clinical review and a referral path come first
- Participants are minors: consent and what happens to the writing need a child-protection review
- The group has lived through recent conflict or disaster; "a specific time" can land on a traumatic memory
- A pilot shows a negative effect

Bring them: the value list, the prompts, and the delivery notes.
