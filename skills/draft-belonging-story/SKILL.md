---
name: draft-belonging-story
description: >-
  Use when newcomers (first-year students, new trainees) read early difficulty
  as proof that people like them do not belong, the setting does include them,
  and a team wants stories from older peers: "a belonging intervention",
  "testimonials for orientation". Plans the collection of real stories, edits
  them, and writes the task in which newcomers advise the next intake. Do not
  use when nobody has named the question newcomers are asking; use
  identify-wise-intervention-target. Not for beliefs about ability; use
  adapt-growth-mindset-message.
license: CC-BY-4.0
metadata:
  title: Peer stories that make early struggle feel normal
  type: atomic
  stage: design
  version: "0.5.1"
  status: published
  reviewed_by: "Internal expert panel of The Agency Fund and Irrational Labs"
  authors: "Zezhen Wu"
  org: TAF
  tested_in: mainly-western
  tags: "belonging, wise-interventions"
  consumes: "wise-intervention-target"
  produces: "intervention-draft"
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.5.1, last updated 17 December 2026.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

## What it does

Drafts a set of stories from older peers that present early difficulty in a new setting as something most newcomers pass through.

**What this adds:** writes no stories where the group is harassed or excluded; takes stories only from real older peers of the same group, each with a difficulty, the doubt it raised, and what changed; labels any story it writes itself "illustration, not for delivery"; includes the task in which newcomers advise the next intake; and says the trials are from US colleges.

The exercise is Walton and Cohen's social-belonging intervention, one of Walton and Wilson's wise interventions: short exercises that change how people interpret their situation.

## When to use it

### Use it when
- Newcomers' own words name the question "do people like me belong here?", and what the setting offers them is known
- Someone asks for "a belonging intervention" or "testimonials from older students"
- A team is about to write the stories itself

### Do not use it when
- Nobody has established which question newcomers are asking; use `identify-wise-intervention-target`
- Their words are about ability ("I am not a math person"); use `adapt-growth-mindset-message`
- They feel judged for who they are or what they lack; use `draft-values-affirmation`

## Before you start

Ask these before drafting the stories, unless already answered.

1. **Required.** The behavior (who, what, when), the transition, and, in newcomers' words with counts, evidence that they read early difficulty as "people like me do not belong here".
2. **Required.** Who in the setting includes the group, and any report of harassment or exclusion, with who was asked. Facts, not plans.
3. **Required.** Older peers of the same group who can be interviewed, or their accounts if already collected.
4. Optional. When, in what form, and by whom the stories are delivered.

If 1 or 3 is missing, ask and stop. If 2 is unknown, write the collection plan only. If 4 is missing, assume one session in the first weeks, led by older peers.

## What it draws on

- Walton, G. M., & Cohen, G. L. (2011). A brief social-belonging intervention improves academic and health outcomes of minority students. *Science*, 331(6023), 1447–1451. https://doi.org/10.1126/science.1198364 Supports: the message, adversity framed as "common and transient".
- Murphy, M. C., Gopalan, M., Carter, E. R., et al. (2020). A customized belonging intervention improves retention of socially disadvantaged students at a broad-access university. *Science Advances*, 6(29). https://doi.org/10.1126/sciadv.aba4677 Supports: steps 3 to 6. Newcomers read stories from the university's own older students, then wrote to a future student.
- Walton, G. M., Murphy, M. C., Logel, C., et al. (2023). Where and with whom does a brief social-belonging intervention promote progress in college? *Science*, 380(6644), 499–505. https://doi.org/10.1126/science.ade4420 Supports: step 2. Among 26,911 students at 22 US institutions, it worked only where students' groups had real opportunities to belong.
- Walton, G. M., & Wilson, T. D. (2018). Wise interventions: Psychological remedies for social and personal problems. *Psychological Review*, 125(5), 617–655. https://doi.org/10.1037/rev0000115 Supports: the framework.

**Where the evidence comes from:** Every large trial is from colleges in the United States. The first trial outside North America, with 86 first-year students, had mixed results, and no field trial in a low- or middle-income country was found. Check locally which group line matters and whether the setting includes the group.

**Replication status:** Replicated in the United States, on condition that the group has real opportunities to belong; untested at scale elsewhere.

## How to do it

1. **Confirm the question** from the newcomers' words. If they are about ability or being judged, say so and stop.
2. **Check the setting, as a gate.** If the group is harassed or excluded, write no stories and say what must change first: a story would ask people to distrust a reading that is correct.
3. **Plan the collection:** six to twelve older peers of the same group, each asked what was hard in the first weeks, what they thought it meant about people like them, and what changed. Tellers consent and approve the edit.
4. **Select and edit.** Keep a story only if it has a concrete early difficulty, the doubt it raised in the teller's words, what changed and when, and a sign that others felt the same. Cut any that promises what the setting lacks. Mark every edit.
5. **Invent nothing.** If no accounts exist yet, write one story labeled "illustration, not for delivery" to show the shape.
6. **Write the advice task:** newcomers write a letter to a future newcomer who doubts they belong. People come to hold an idea by explaining it ("saying is believing"). Offer a spoken version, and say truthfully where the letters go.
7. **Fix delivery and outcome:** once, before the first setback, with newcomers cast as helping the next intake; persistence or completion on a named date, against a comparison group. A belonging survey shows only that the stories landed.
8. **State the record** and promise no effect size.

See `references/worked-example.md` for a complete run.

## Output template

```markdown
<Two or three plain sentences to the user: whether the setting includes the group and so whether stories can be delivered, whether the stories come from collected accounts or are still to be gathered, and that the trials are from US colleges, so no effect is promised.>

# Stories from older peers for <the newcomers, in a few words>

**Behavior:** <who, what, when>
**Transition:** <when the setting is new; when the first setback tends to come>
**The question newcomers are asking:** "<in their words>" (<n of N; source>)
**Group:** <in its own terms>

## Does the setting include them?
- **Who includes them:** <facts, with their source>
- **Harassment or exclusion:** <facts, with their source; or "none reported", and who was asked>
- **Verdict:** <delivers / does not deliver: what must change first, and no stories follow / not verified: collect, do not deliver>

## Collecting the stories
- **Tellers:** <n older peers of the same group; how chosen; consent>
- **Questions:** <what was hard; what you thought it meant; what changed, and when>
- **Who interviews, when:** <...>

## Stories (working copy; final wording in the tellers' language)
### <pseudonym, year>
<the difficulty; the doubt, in the teller's words; what changed and when; the sign that others felt it; [edits marked]>
<repeat for at least four collected accounts; or one story headed "Illustration, not for delivery">

## The line that introduces the stories
<who was asked, and what most of them said; "most" only if the collection shows it>

## Advice task
<the prompt: how the stories match your first weeks; a letter to a future newcomer; the spoken version; where the letters go>

## Delivery
- **When:** <once; before which setback>
- **Form and run by:** <session, booklet, or audio; older peers>

## How you will know
- **Outcome:** <persistence or completion; date>
- **Judged on:** <the group; the comparison group>
- **Shows only that the stories landed:** <a belonging item>

## What trials have found
<what trials found and where; no effect size promised>

## A small test before use
<five to ten newcomers and two older peers read the set; pass if newcomers recognize the difficulties and no story promises what the setting lacks>

## What to check before relying on this
- <the fact about the setting most likely to be a hope>
- <the story whose difficulty least resembles the newcomers'>

## Where you could go from here
<One line saying the story set is done, or, if the setting check failed, that no stories were written and why.>
<Two or three next moves that fit what this run found, each with why it would help and when it fits. Candidates:
- `plan-prototype-test`, when stories from collected accounts exist and the small test above needs a full plan: who takes part, what they are asked, and which answers send a story back
- `audit-intervention-ethics`, before delivery, when the group is defined by a stigmatized status, newcomers are minors, or a teller could be recognized from their story
- `design-pilot-feasibility-study`, once the small test has passed and a comparison is planned, to find out first whether the session can run as written
- `identify-wise-intervention-target`, when newcomers' words point to something other than belonging, or too few of them name the question
- older peers of the same group, when no accounts have been collected yet: nothing can be delivered until their stories exist
- a safeguarding lead or the institution's leadership, when the check found harassment or exclusion: what must change first is theirs to change>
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

- **An illustration that gets used.** A story written to show the shape is easy to print and hand out. Presented as real, it is a deception.
- **The star alumni.** Institutions nominate their most successful graduates, whose stories tell a newcomer that others found it easy.
- **Stories in place of inclusion.** They cost nothing, so they get offered where the fix is a warden who acts.
- **Quoting the first study.** It halved a gap among 92 students; the large trial found an effect only under a condition.

## When to bring in a specialist

Tell the user to consult a safeguarding lead or the institution's leadership, with a local qualitative researcher, when:
- The group reports harassment or discrimination; the fix is institutional
- The group is defined by a stigmatized status (ethnicity, caste, religion, disability); a published story can expose its teller
- Newcomers are minors or recently displaced; a counselor should review the stories
- The rollout is institution-wide or national; an evaluator should pre-register a test first

Bring them: the newcomers' words, the check of the setting, and the stories.
