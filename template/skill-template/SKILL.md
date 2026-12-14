---
# Copy this folder to skills/<your-skill-name>/ and rename it. The folder name
# and the `name` field must match. Delete these comments when done.
# Run: uv run scripts/besci_validate.py skills/<your-skill-name>
name: your-skill-name
description: >-
  Use when <the situation or user intent that should fire this skill, in the
  words a user would use>. Do not use when <the nearest adjacent intent>; use
  <other skill>. Not for <a second thing people confuse this with>.
license: CC-BY-4.0
metadata:
  title: Human-readable title for the catalog
  type: atomic                 # atomic | meta
  stage: diagnose              # define | diagnose | design | measure | test | analyze | implement
  version: "0.1.0"
  status: draft
  authors: "Your Name"
  org: TAF                     # TAF | IL | community
  tested_in: mainly-western    # beyond-western-holds | beyond-western-differs | mainly-western | not-applicable
  tags: "framework-name, method-name"
  consumes: ""                 # io_types ids for the inputs the skill cannot run without
  produces: ""                 # exactly one io_types id: the thing the output template is
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.1.0, last updated <day month year of the top CHANGELOG.md entry, such as 14 December 2026>.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

## What it does

One sentence, no "and".

**What this adds:** <what the skill makes the AI do that it would not do unprompted: a fixed output, a required check, a decision rule, verified sources, or a search or script call>

## When to use it

### Use it when
- A user says something like "..."
- A user has <input state> and asks for <operation>
- A team is about to <common mistake this skill prevents>

### Do not use it when
- The user wants <adjacent thing>; use <other skill or resource>
- The input is still <too vague / too far upstream>; use <other skill> first

## Before you start

Ask these before producing the output, one per reply, as the shared voice block describes. Do not ask anything the user has already answered. Start with what the team already has (today's version, its own past results), not with what an expert would want.

1. **Required.** <An input, named by what it is, not by which skill made it.> Choices: a) <…> b) <…> c) <…>
2. **Required.** <A question that changes which branch of the method applies.>
3. Optional. <A question that improves the output if known.>

If 1 or 2 is missing, ask and stop. If 3 is missing, assume <default> and say so.

<!-- Or, if the skill does not need to ask:
Not applicable: <one real sentence saying why>.
-->

## What it draws on

- Author, A., & Author, B. (Year). Title. *Venue*. https://doi.org/... Supports: <what it supports in this skill>.
- Author, C. (Year). Title. *Venue*. https://... Supports: <...>.

**Where the evidence comes from:** <Which countries and populations were studied. What was found outside wealthy Western countries. What to check where the user works. Three sentences at most; the detail is in `references/evidence.md`.>

**Replication status:** <Replicated / mixed / contested / single study, in one sentence.>

## How to do it

1. <First step, imperative, with the reason it matters if not obvious.>
2. <Second step.>
3. <Produce the output using the template below. Fill every placeholder or say why it is blank.>

See `references/worked-example.md` for a complete run.

## Output template

**The opening:**

```
**<A bold title naming the run, in plain words>**
<One sentence on what this run helps with, in everyday words.>
For example: <one concrete, everyday example that works for any program>.
<One sentence on why it matters: what goes wrong without it.>
Here's how we'll get there together:
1. <Step one, with its reason.>
2. <Step two, with its reason.>
3. <Step three, with its reason.>
```

**The short answer** (give only this unless the user asks for more):

```markdown
**<The thing the user asked for, in their units or words>**

**Why:** <one plain sentence on where it comes from>

**Next:** <one line: the next step you would lean toward and why>

Want to see how I got there? <one line on what the full working shows>
```

**The full working**, on request:

```markdown
# <Title of the output, in plain words>

**Context:** <who, what, when, carried over from the user's answers>

## <Section 1, in words a program designer would use>
- <item>

## <Section 2>
- <item>

## What to check before relying on this
- <the assumption most likely to be wrong>

## Where you could go from here
<One line saying the <output> is done.>
<Two or three next moves that fit what this run found, each with why it would help and when it fits. Candidates:
- `<other-skill>`, when <condition>
- `<other-skill>`, when <condition>
- <a step outside the library: records to check, people to ask>, when <condition>>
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

- <A failure mode the model is prone to with this method, and the instruction that prevents it. Not a repeat of a step above.>
- <An input that breaks the method.>
- <Something the skill must refuse to do.>

## When to bring in a specialist

Tell the user to consult a <kind of specialist> when:
- <concrete condition>
- <concrete condition>

Bring them: <what to prepare so the conversation is efficient>.

<!-- Or:
Not applicable: <one real sentence saying why this narrow technical skill has no judgement call a user could get wrong>.
-->
