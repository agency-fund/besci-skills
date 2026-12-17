---
name: adapt-survey-for-phone-mode
description: >-
  Use when a questionnaire written for face-to-face interviews has to be asked
  by voice call: "can we do the endline by phone?", "how do we ask the
  showcard questions on a call?", "how long can a phone survey be?". Cuts the
  instrument to a call length, rewrites what respondents had to see, and sets
  the call rules, who the calls will miss, and a check on whether answers
  differ by phone. Do not use when the questions are not written yet; use
  draft-survey-items. Not for testing the phone version with respondents; use
  draft-cognitive-interview-script.
license: CC-BY-4.0
metadata:
  title: Move a face-to-face survey to the phone
  type: atomic
  stage: measure
  version: "0.5.1"
  status: published
  reviewed_by: "Internal expert panel of The Agency Fund and Irrational Labs"
  authors: "Zezhen Wu"
  org: TAF
  tested_in: beyond-western-differs
  tags: "measurement, survey-design, quantitative"
  consumes: "survey-items"
  produces: "survey-items"
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.5.1, last updated 17 December 2026.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

## What it does

Converts a face-to-face questionnaire into a version that can be asked by voice call.

**What this adds:** cuts by decision to a stated call length and lists what was dropped; converts every item that relied on something seen; compares who the phone numbers reach with who the survey is about; gates sensitive items on a privacy check; and treats a change from a face-to-face round as possibly caused by the phone until a planned comparison says otherwise.

## When to use it

### Use it when
- A face-to-face questionnaire must be fielded by phone ("can we do the endline by phone?")
- A questionnaire uses showcards, ladders, or pictures that cannot be shown on a call
- Someone asks how long a phone survey can be, or whom the calls will miss

### Do not use it when
- The questions are not written yet; use `draft-survey-items`
- The questionnaire has to go into another language; use `translate-survey-instrument`
- The phone version exists and needs testing with respondents; use `draft-cognitive-interview-script`
- The question is how many numbers to call; use `estimate-sample-size`

## Before you start

Ask these before producing the phone version. Do not ask anything the user has already answered.

1. **Required.** The questionnaire as asked face to face, with its showcards, and its length in minutes.
2. **Required.** A live call (an interviewer phones) or IVR (recorded questions answered on the keypad), and why phone.
3. **Required.** Where the phone numbers come from, and who owns or shares those phones, by sex.
4. **Required.** The decision the survey informs, and the items it cannot do without.
5. Optional. Which items are sensitive; whether some face-to-face interviews are possible.

If 1 to 4 are missing, ask and stop. If 5 is missing, treat items on health, violence, sex, money, and politics as sensitive, and mark the face-to-face comparison "not confirmed".

## What it draws on

- Dabalen, A., Etang, A., Hoogeveen, J., Mushi, E., Schipper, Y., & von Engelhardt, J. (2016). *Mobile Phone Panel Surveys in Developing Countries: A Practical Guide for Microdata Collection*. World Bank. https://doi.org/10.1596/978-1-4648-0904-0 Supports: short questions with few answer categories; the 15 to 30 minute call, as common practice, not evidence.
- Gibson, M., & Kopper, S. (2021). *Resources for conducting remote surveys*. Abdul Latif Jameel Poverty Action Lab (J-PAL). https://www.povertyactionlab.org/resource/resources-conducting-remote-surveys Supports: the 30-minute ceiling; logging every call attempt.
- Krosnick, J. A., & Presser, S. (2010). Question and questionnaire design. In P. V. Marsden & J. D. Wright (Eds.), *Handbook of Survey Research* (2nd ed., pp. 263–313). Emerald. https://web.stanford.edu/dept/communication/faculty/krosnick/docs/2010/2010%20Handbook%20of%20Survey%20Research.pdf Supports: asking a scale as two questions when read aloud.
- Greenleaf, A. R., Diakabana, H., & Lau, C. (2026). Computer-assisted mobile phone interviews in low- and middle-income countries through a total survey error framework. *Public Opinion Quarterly*, 90(3), 878–910. https://doi.org/10.1093/poq/nfag023 Supports: steps 5 and 7.

**Where the evidence comes from:** Almost all from low- and middle-income countries. A review of 36 studies in 21 of them found phone samples most often miss less educated and poorer people, and often women; which ages and places are missed differs by country. Simple yes-or-no questions were answered well, but a consumption module in Ethiopia returned 23% lower spending by phone; check locally who owns each phone.

**Replication status:** Replicated that less educated and poorer people are missed; mixed for whether answers differ by phone.

## How to do it

1. **Cut by decision.** Keep the items the decision needs; mark the rest "drop" or "later call". Target 30 minutes or less for a live call, less for IVR. Reading faster is not a cut.
2. **Convert every item that relied on something seen.** Ask a rating scale in two steps, direction then strength ("satisfied or dissatisfied?", then "very or somewhat?"), because a long scale is hard to hold when read aloud. Describe both ends of a ladder in words. Turn a card list into yes-or-no questions. Record each item's old and new format, and flag it for testing aloud.
3. **Rewrite instructions for the ear:** short sentences, choices repeated in every question; for IVR, one idea and few choices per prompt.
4. **Write the call rules:** spoken consent; attempts spread over times and days; call-backs; when a number is retired; airtime payment; a log of every attempt: day, time, who answered.
5. **Compare who the numbers reach with who the survey is about.** State who owns or shares the phones and who will be missing. Ask for the intended respondent by name; never interview whoever answers.
6. **Gate sensitive items.** Before each, ask whether the respondent is alone and can speak freely; call back if not. On a shared phone, drop an item whose answer could harm the respondent if overheard.
7. **Plan the mode check.** A change since a face-to-face round may come from the phone. Interview a random subsample face to face on the core items and name the difference that would change the conclusion, or state what cannot be claimed without it.

See `references/worked-example.md` for a complete run.

## Output template

```markdown
<Two or three plain sentences to the user: the call length you cut to and what had to go, the group the calls are most likely to miss, and that a change since the face-to-face round may come from the phone until the comparison says otherwise.>

# Phone version: <survey name>

**Call type:** <live call / IVR>  **Face-to-face length:** <minutes>  **Target call length:** <minutes>
**Why phone:** <cost / access / safety / timing>
**Decision the survey informs:** <...>

## 1. Items kept and dropped
| Item or module | Decision it feeds | Keep / drop / later call | Why |
|---|---|---|---|
| <...> | <...> | <...> | <...> |

## 2. Converted items
| Item | Face-to-face format | Phone format | Words as spoken |
|---|---|---|---|
| <...> | <showcard, 5 points> | <two steps: direction, then strength> | <exact words> |

## 3. Consent and spoken instructions
<consent as read; how the respondent is identified; the instruction that precedes the questions>

## 4. Call rules
- **Attempts:** <number, spread over which times and days>
- **Call-backs:** <rule>
- **Number retired when:** <rule>
- **Interviewer language:** <...>
- **Airtime payment:** <amount; when sent>
- **Logged for every attempt:** <day, time, outcome, who answered, language>

## 5. Who the calls will reach
- **Whose phones:** <own / shared / someone else's, by sex and wealth where known>
- **Who will be missing:** <...>
- **How the intended respondent is asked for:** <...>

## 6. Sensitive items
| Item | Keep behind the privacy check / drop / refer | Why |
|---|---|---|
| <...> | <...> | <...> |

**Privacy check as spoken:** <...>

## 7. Mode check: does the phone change the answers?
<the face-to-face subsample and how it is drawn; items compared; the difference that would change the conclusion; or what cannot be claimed without it>

## 8. Converted items to test aloud
<items, and what to listen for>

## What to check before relying on this
- <the group the numbers are most likely to miss>
- <the converted item most likely to be answered differently by phone>

## Where you could go from here
<One line saying the phone version is done.>
<Two or three next moves that fit what this run found, each with why it would help and when it fits. Candidates:
- `draft-cognitive-interview-script`, when converted items (a ladder, a two-step scale, a card turned into yes-or-no questions) should be heard by a few respondents before fielding
- `translate-survey-instrument`, when the rewritten wording must be asked in a language it has not yet been translated into
- `estimate-sample-size`, when the question becomes how many numbers to call, or whether the face-to-face subsample can detect a gap that would change the decision
- a few days of pilot calls with the attempt log, when it is unclear whether the intended respondents, especially those on someone else's phone, can be reached at all
- an ethics reviewer and a survey methodologist with phone experience, when sensitive items would be asked on shared phones>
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

- **Weights offered as the fix.** Reweighting a phone sample to match the population mostly failed to remove the bias in four African countries. Report who is missing anyway.
- **Long modules moved intact.** A detailed consumption module or a household roster tires people on a call. Collect it face to face or leave it out.
- **IVR treated as a cheap live call.** In Nigeria the response rate was 3% for IVR against 15% for live calls.

## When to bring in a specialist

Tell the user to consult, before fielding:
- An ethics reviewer and a survey methodologist with phone experience, when the survey asks about HIV status, partner violence, or illegal income and phones are shared: they decide whether to ask by phone at all
- A sampling statistician, when the people the program is for are those least likely to have a phone
- Someone who has fielded IVR there, when IVR is planned for respondents with little schooling and no pilot has run

Bring them: the source of the numbers, who owns the phones, the sensitive items, the call rules, and the mode check.
