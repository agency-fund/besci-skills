---
name: draft-lever-content
description: >-
  Use when an intervention has been chosen and the team needs the words: a
  text message, a script, a poster, a sign, app wording. Also use to check
  existing copy against the technique it is meant to deliver. Drafts the
  content, ties every line to what the technique requires, and sets the
  comprehension test it must pass before launch. Do not use when the
  intervention is not yet chosen; use select-intervention-levers. Not for a
  technique with its own skill, such as write-social-norm-message.
license: CC-BY-4.0
metadata:
  title: Write an intervention's messages and scripts
  type: atomic
  stage: design
  version: "0.6.1"
  status: published
  reviewed_by: "Internal expert panel of The Agency Fund and Irrational Labs"
  authors: "Joe Speed, Zezhen Wu, Magda Bober"
  org: IL
  tested_in: beyond-western-differs
  tags: "behavior-change-techniques, east, message-design"
  consumes: "intervention-levers"
  produces: "intervention-draft"
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.6.1, last updated 17 December 2026.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

## What it does

Drafts the words for an intervention that has already been chosen.

**What this adds:** states what the chosen technique must contain; ties every line of the draft to that requirement and cuts lines that deliver nothing; makes no claim about what other people do without a named data source; labels copy not in the audience's language as working copy for a native speaker to redraft; and sets a comprehension test with a sample size and a pass mark.

## When to use it

### Use it when
- An intervention is chosen and someone asks for "the message", "the script", "the sign", or "the app wording"
- A field team is about to write the copy on the spot
- Draft copy exists and the team wants to know whether it delivers the technique or only reads well

### Do not use it when
- The intervention is not chosen, or is named only as a category ("change the environment", "educate people"); use `select-intervention-levers`
- The technique has its own skill: `write-social-norm-message`, `choose-message-frame`, `design-reminder-schedule`, `draft-implementation-intention-prompt`, `draft-values-affirmation`, `draft-belonging-story`, or `adapt-growth-mindset-message`

## Before you start

Short replies, one question each. The first reply is the opening (see "Output template") as normal text, then the first question. Each question sits under a `---` line and **Question** alone on its own line, in one or two lines, with lettered choices. The opening replaces "answer the question first"; the short answer's Next line replaces the closing. If their notes hold inputs, first confirm them in up to three lines, then ask only what is missing.

Ask these before drafting. Do not ask anything the user has already answered.

1. **Required.** What people see or hear today, before any change. Choices: a) Something already exists. Here it is: … b) We'll add something new on top of what they get today: … c) Nothing yet. This is completely new. d) We're not sure yet what we'll compare the new version against.
2. **Required.** The chosen intervention: the technique, the barrier it answers, and the behavior (who does what, when).
3. **Required.** The channel and format, its limits, and how the team knows the audience uses it.
4. **Required.** The final copy's language, the audience's reading level, and who on the team speaks that language natively.
5. Optional, and only if the draft would say what other people do: data, with its source, on how many already do the behavior.

Today's version is usually the control: a) new versions change only what is tested; b) the addition leaves today's content untouched; c) the comparison is nothing or before-and-after; d) settle the comparison first. If 2 names only a category, say so, point to the skill that chooses one, and draft nothing. If 3 stays missing, mark the channel "unconfirmed"; if 4, write English working copy and say so; if 5, make no claim about what others do.

After the answer to 1, say warmly in two plain lines how the team will know it works, filled in with their details: "Here's how we'll know if it works: some people get [today's version] and others get [the new version], and we see which gets more [what you count]. We keep [the part you count with] exactly the same, because if that changed too, we couldn't tell whether a difference came from your idea or just from new wording." With b), say the addition is the only difference. With c), say there is nothing to compare against yet, so the team compares people who get it with people who don't, or before with after, and that this choice comes first.

With several versions, draft each, changing only what is tested, and keep any question the team counts replies to word for word. A version whose technique has its own skill is still drafted here; name that skill as an option.

## What it draws on

- Kok, G., Gottlieb, N. H., Peters, G.-J. Y., et al. (2016). A taxonomy of behaviour change methods: An Intervention Mapping approach. *Health Psychology Review*, 10(3), 297–312. https://doi.org/10.1080/17437199.2015.1077155 Supports: the trace. A method works only if its practical form keeps the conditions that make it effective.
- Kettle, S., & Persian, R. (2022). *Target, Explore, Solution, Trial, Scale: An introduction to running simple behavioural insights projects*. The Behavioural Insights Team. https://www.bi.team/wp-content/uploads/2022/11/BIT-Handbook-How-to-run-simple-BI-projects.pdf Supports: the drafting rules, and testing a draft by asking people to use it.
- The Behavioural Insights Team (2024). *EAST: Four simple ways to apply behavioural insights* (revised and updated edition). https://bi.team/wp-content/uploads/2014/04/BIT-EAST.pdf Supports: the EAST check (easy, attractive, social, timely).

**Where the evidence comes from:** The drafting rules come from a UK team's trials of letters, emails, and texts, mostly in wealthy Western countries. Large trials of rewritten tax messages in Guatemala and Indonesia found that a message beat no message, and that which rewrite did best depended on what it added. Reading level, idiom, and channel are local, so test the draft on people from the audience.

**Replication status:** Mixed. Clearer messages have raised response in many trials, but not every rewrite works: in Guatemala two of four rewritten letters raised payment.

## How to do it

1. **State what the technique must contain:** the ingredient without which it would be a different technique. Copy it from the published definition if you have it open; otherwise mark your wording "paraphrase".
2. **Fix the channel, its limits, and the moment** the person decides. Limits: WhatsApp, up to 3 buttons of about 20 characters and an approved template; SMS, about 160 characters; a script, the speaker's seconds; a sign, a few seconds' reading at a distance. Recheck in the final language.
3. **Write the language note.** A native speaker writes the final version afresh from the working copy, because a translation carries the wrong register and idiom. If the team has no native speaker, say a local writer is needed.
4. **Draft the content.** Start from today's version and keep what works. Put the key message first, ask for one action, say how to do it, and cut what is not needed to act. A ten-year-old should understand it.
5. **Trace every line.** Beside each element, write the part of step 1's requirement it delivers. Cut an element that delivers nothing, or label it scaffolding (a greeting). Then cover the technique's name: if the copy could now belong to any campaign, redo the trace.
6. **Write the delivery notes:** who the content appears to come from and why this audience trusts them; when it arrives; how many times before it is ignored or resented.
7. **Run the EAST check.** Under "social", make a claim about what others do only with a named data source; otherwise write "none made" and why.
8. **Set the test before launch.** At least five people from the audience see the final-language version with no explanation first, then say or show what it asks of them. State the pass mark. "Do you understand?" does not count; people say yes to please.
9. **Say what the content cannot do:** what must exist for it to work, and which claims still need checking.

See `references/worked-example.md` for a complete run.

## Output template

**The opening:**

```
**Draft the wording**
Let's write the exact words people will see or hear: a message, a script, a sign, or a screen.
For example, a reminder that says "Your appointment is on Monday" could become "Your appointment is Monday at 10. Reply 1 to confirm."
Small changes in wording can decide whether people act, so every line needs a reason to be there.
Here's how we'll get there together:
1. Start from what people see today, so we keep what already works.
2. Check the idea you chose, who it's for, and the limits of the format, like how many buttons a message can have.
3. Write the draft, with every line doing a job.
4. Plan a quick check with a few people before launch, to make sure they understand it.
```

Give only the short answer; the full working comes on request.

**The short answer:**

```markdown
**Draft wording: <the intervention, in a few words>**

<The copy, ready to use and within the format's limits. With several versions, one labelled block each, with today's version first, labelled "Today's version (what we compare against)". When the final language differs, label the copy "English draft for your <language> speaker to rewrite".>

**Must contain:** <the ingredient without which this is a different technique; "(paraphrase)" unless copied from the published definition>

**Before launch:**
- <who writes the final-language version, if this is a draft in another language>
- <who checks any health, financial, or legal fact, and any approval the channel needs, such as WhatsApp approving new text>
- <at least five people from the audience see it with no explanation first and say what it asks; the pass mark>

**Next:** <one line: the next move you would lean toward and why>

Want the full working? I can show what each line delivers, the delivery notes, and the EAST check.
```

**The full working**, on request:

```markdown
# Draft wording: <the intervention, in a few words>

**Behavior:** <who does what, when>
**Barrier it answers:** <the confirmed barrier>
**Technique:** <name; taxonomy label if known>
**What it must contain:** <the ingredient without which this is a different technique; "(paraphrase)" unless copied from the published definition>
**Channel and moment:** <channel and format; when and where it reaches the person; "unconfirmed" if nobody has checked that the audience uses it>
**Language note:** <language of the final copy; who drafts it; whether the copy below is working copy>

## Draft content
<the literal copy: message text, script lines, sign wording, screen text>

## What each part of the draft delivers

| Part | What it delivers |
|---|---|
| "<quoted element>" | <the part of "what it must contain" it delivers; or "scaffolding: <why it stays>"> |

## Delivery notes
- **Sender:** <who it appears to come from; why this audience trusts them>
- **Timing:** <when, relative to the moment of decision>
- **How often is too often:** <how many times before it is ignored or resented>

## EAST check: is it easy, attractive, social, and timely?
- **Easy:** <the one action; the reading-level check>
- **Attractive:** <what draws attention at the moment of delivery>
- **Social:** <the claim about what others do, with its data source; or "none made: <why>">
- **Timely:** <how delivery meets the moment>

## Test before launch
<who, how many, what they are asked to say or do, the pass mark; run on the final-language version>

## What this content does not do
- <what must exist for the content to work; which claims still need checking>

## Where you could go from here
<One line saying the draft is done.>
<Two or three next moves that fit what this run found, each with why it would help and when it fits. Candidates:
- `plan-prototype-test`, when the team wants to see what a few people from the audience do with the draft, not only whether they understand it
- `audit-intervention-ethics`, before the draft reaches people, and especially when it sets a default, makes a claim about others, or comes from someone with a hold over the audience
- `select-messenger`, when nobody has checked that the audience trusts the sender
- `choose-trial-design`, when the team is not sure what the new versions should be compared against
- `choose-message-frame`, when the copy states a consequence and the team is unsure whether to put it as a gain or a loss
- a native speaker from the audience, when the copy above is working copy in another language>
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

- **A second technique slipped in.** "While we're at it, add a pledge." One draft delivers the one technique that was chosen; an added one is an intervention nobody diagnosed.
- **A text message by habit.** Most published examples are texts, so drafts default to them. When the barrier sits at a place (a kiosk, a clinic desk), the content belongs there.
- **A passed test read as proof.** The test shows that people understand the request, not that they will act on it.

## When to bring in a specialist

Tell the user to consult the relevant specialist when:
- The copy states a health, financial, or legal fact: a clinician, compliance lead, or lawyer checks it first, because a comprehension test does not check truth
- The audience includes children, people in crisis, or a stigmatized group: a safeguarding or community review comes before the test
- The test fails twice: a qualitative researcher judges whether the technique, the channel, or the wording is at fault

Bring them: what the technique must contain, the draft with its trace, and the test results so far.
