---
name: design-pilot-feasibility-study
description: >-
  Use when a team plans a small first run of a program before a larger trial
  or a scale-up ("let's pilot it with 50 people first") and must decide what
  the pilot has to show: whether people can be recruited and kept, the
  program delivered, and the data collected. Sets go, amend, and stop
  thresholds before fieldwork. Do not use when a few people from the
  audience should first react to a draft; use plan-prototype-test. Not for
  whether the program works; use plan-evaluation-design.
license: CC-BY-4.0
metadata:
  title: Design a pilot that tests feasibility, not effect
  type: atomic
  stage: test
  version: "0.6.1"
  status: published
  reviewed_by: "Internal expert panel of The Agency Fund and Irrational Labs"
  authors: "Zezhen Wu, Magda Bober"
  org: TAF
  tested_in: not-applicable
  tags: "experimental-design, process-evaluation, implementation-science"
  consumes: "intervention-draft"
  produces: "pilot-plan"
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.6.1, last updated 17 December 2026.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

## What it does

Designs a pilot that tests whether a planned trial or scale-up can run, not whether the program works.

**What this adds:** each feasibility question becomes a rate with go, amend, and stop lines fixed before fieldwork from the main study's needs; the pilot is sized by the computed margin on those rates, not by power; each band names its change to the main study; interviews with dropouts and deliverers; no sizing from the pilot's effect.

## When to use it

### Use it when
- Someone says "let's pilot it with 50 people first" without saying what the pilot must show
- A funder or ethics board asks for a feasibility study or progression criteria
- A team is about to size a main trial from a pilot's effect

### Do not use it when
- The team wants a few people from the audience to react to or try a draft before any pilot; use `plan-prototype-test`
- The question is whether the program works and how the outcome is measured; use `plan-evaluation-design`

## Before you start

Short replies, one question each, each under a `---` line and **Question** alone on its own line, with lettered choices where the answer is one of a few options. Start with the opening (see "Output template"), then offer three ways in: a) answer the questions below; b) be interviewed one question at a time; c) point me to a project brief or folder. Do not ask anything the user has already answered.

1. **Required.** The intervention: what is delivered, by whom, to whom, how often, through what channel.
2. **Required.** What the pilot leads to: a trial (unit of randomization, outcome and how it is collected, planned size, assumed attrition) or a scale-up (where, delivered by whom), or "not designed yet".
3. **Required.** The pilot's resources: people or sites, duration, staff, and who can run short interviews.
4. Optional. The team's biggest worry: recruitment, dropout, delivery, acceptance, or data.

Whichever way in, before planning show what you gathered as a short list, each item marked "from you" or "from files", and ask: "Anything wrong or out of date?" Files are often old. If 1, 2, or 3 is missing, ask and stop. If nothing is designed yet, mark every line provisional. If 4 is missing, weight headings equally.

## What it draws on

- Skivington, K., Matthews, L., Simpson, S. A., et al. (2021). A new framework for developing and evaluating complex interventions: update of Medical Research Council guidance. *BMJ*, 374, n2061. https://doi.org/10.1136/bmj.n2061 Supports: a feasibility study "designed to assess predefined progression criteria" on the evaluation (recruitment, data collection, retention, outcomes) and the intervention (delivery, acceptability, adherence, capacity of providers).
- Eldridge, S. M., Chan, C. L., Campbell, M. J., et al. (2016). CONSORT 2010 statement: extension to randomised pilot and feasibility trials. *BMJ*, 355, i5239. https://doi.org/10.1136/bmj.i5239 Supports: criteria to proceed, proceed with amendments, or not proceed; a size "based on the feasibility objectives"; no test of effectiveness, and no reliance on the pilot's effect estimate, which is imprecise.
- World Health Organization & ExpandNet (2011). *Beginning with the end in mind*. https://www.who.int/publications/i/item/9789241502320 Supports: piloting in the settings and institutions that would scale the program, keeping "externally provided nonreplicable inputs to a minimum".

**Where the evidence comes from:** The method makes no claim about how people behave. The trial guidance comes from clinical and public-health research; the guidance on piloting for scale-up from WHO and ExpandNet, whose tools have been used in Africa, Asia, and Latin America. What varies by setting is the rates, which move with season, site, and who must agree before anyone is approached.

**Replication status:** Not applicable; this is method guidance. OECD lists "indicators of what effect size of the intervention to expect" among a pilot's purposes; the trial guidance warns against this, and the skill follows it.

## How to do it

1. **State what the pilot serves:** the intervention and the trial or scale-up, so each line traces to it.
2. **Write the feasibility questions as rates or counts** under five headings: recruitment (share of eligible people who enroll; enrollments per week), retention (share still in at endline), delivery (share of planned contacts delivered as designed), acceptability (share who keep using it), and outcome data (share with a usable outcome). Name each denominator: a rate over the wrong group flatters.
3. **Set go, amend, and stop lines (progression criteria) before fieldwork,** from what the main study needs: retention from the attrition the main sample assumes, recruitment from the enrollment its timeline needs. Each amend band names the change it triggers.
4. **Size the pilot by its margin of error.** This sizes the pilot for its feasibility rates only; never compute the main trial's sample size here, which belongs to the sample-size skill after the pilot. For the rate that matters most, the 95% margin is about 1.96 × √(p(1 − p)/n): with 60 people and a rate near 80%, ±10 points. Choose n so the margin is narrower than the gap between go and stop, and report each site's rate where sites may differ.
5. **List the main trial's inputs the pilot will measure,** such as take-up, attrition, and the outcome's baseline, and write: "This pilot's effect estimate will not be used to size the main trial."
6. **Plan short interviews** with refusers, dropouts, and deliverers, each with its one question, interviewer, and timing. A rate never says why.
7. **Choose typical sites and routine conditions:** the staff, resources, and season of the main study. Say what the chosen sites leave unknown.
8. **Tabulate what changes in the main study** under each result, and outline the report.
9. **Go through it with the user one area at a time.** After the short answer, take the five headings in turn, starting with the team's biggest worry. For each: what it checks, why it matters for the main study, the go, amend, and stop lines, and "Does this fit your setup?" Adjust before moving on. Say "the group you count over" rather than "denominator". Offer the full plan as one document at the end.

See `references/worked-example.md` for a complete run.

## Output template

**The opening:**

```
**Plan a pilot that shows whether your study can run**
Before a big trial or roll-out, a small pilot checks the practical things: can you find enough people, do they stay, is it delivered as planned, and can you collect the data?
For example, a pilot might show that only 4 in 10 eligible people sign up, when the main study needs 7 in 10.
It's worth doing because these problems are cheap to fix now and expensive to discover halfway through a trial. A pilot won't tell you whether the program works; it tells you whether the study can.
Here's how we'll get there together:
1. Gather what you already know, and check it with you.
2. Decide what the pilot must check, starting with your biggest worry.
3. Set clear go, change, and stop lines for each check, before the pilot starts.
4. Go through them with you one at a time, then put the full plan in one document.
```

**The short answer** (first, before the walk-through): two or three plain sentences: what the pilot is for, the one thing most likely to go wrong, and the size that pins it down. Then "Shall we go through the checks one at a time?" (step 9).

**The full plan**, at the end of the walk-through or on request:

```markdown
<Two or three plain sentences to the user: the rate the pilot most needs to pin down and the size that does it, the line that would stop or change the main study, and that the pilot will not show whether the program works.>

# Pilot plan: <program>

**Intervention piloted:** <what, by whom, to whom, how often, channel>
**What it prepares for:** <the trial: unit, outcome, planned size, assumed attrition; or the scale-up; or "not designed yet: thresholds provisional">
**What this pilot is not for:** estimating the program's effect. Its effect estimate will not be used to size the main trial.
**Figures the main trial needs that it will measure:** <take-up, attrition, baseline, ...>; not measured: <...>

## Feasibility questions and their go, amend, and stop lines (progression criteria)
| Heading | Question (rate or count, with its denominator) | Go | Amend | Stop | Why this line |
|---|---|---|---|---|---|
| Recruitment | <...> | <...> | <...> | <...> | <derived from the main study's ...> |
| Retention | <...> | | | | |
| Delivery | <...> | | | | |
| Acceptability | <...> | | | | |
| Outcome data | <...> | | | | |

## Pilot size
<the rate that matters most; n; its 95% margin, with the arithmetic; how that compares with the gap between go and stop; duration>

## Sites and conditions
<which sites and why they are typical; who delivers it, with what resources; season; what these sites leave unknown>

## Interviews
| Who | The one question | Asked by | When |
|---|---|---|---|
| <refusers / dropouts / deliverers> | <...> | <...> | <...> |

## What changes in the main study
| Question | If go | If amend | If stop |
|---|---|---|---|
| <...> | <no change> | <named change> | <named stop or redesign> |

## Outline of the pilot report
1. Participant flow: approached, eligible, enrolled, retained, with usable outcome data
2. Each question: line, observed rate with its margin, decision
3. Interview reasons
4. Changes to the main study
5. Any difference in outcomes, labeled "not a basis for sizing the main trial"

## What to check before relying on this
- <the assumption most likely to be wrong>

## Where you could go from here
<One line saying the pilot plan is done.>
<Two or three next moves that fit what this run found, each with why it would help and when it fits. Candidates:
- `estimate-sample-size`, after the pilot, to recompute the main trial's sample from the observed retention, take-up, or baseline, never from the pilot's effect
- `choose-trial-design`, when the main study is "not designed yet" and every line is provisional until it is
- `plan-evaluation-design`, when the main study's outcome or how it will be collected is still open, so the outcome-data line has nothing firm to check
- `plan-prototype-test`, when acceptability is the biggest worry and nobody from the audience has yet seen the draft
- the people who would deliver it at scale (health workers, dealers, district staff), when it is unclear whether the pilot's sites and conditions match what the main study will have
- an ethics reviewer, when the pilot involves medication, clinical care, children, or people who depend on the organization>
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

- **A good-looking effect becomes the case for the trial.** "The pilot showed a 15-point gain" reaches the funder without its interval, though a pilot's comparison is too noisy to carry it.
- **A pilot run with help the main study will not have.** Research staff deliver it, a project vehicle carries supplies, the best clinic hosts it; the rates then describe a program that will not exist.
- **No stop line.** Teams avoid writing one because stopping feels like failure; a pilot that cannot stop the trial is not testing it.

## When to bring in a specialist

Tell the user to consult a specialist when:
- The team wants to size the main trial from the pilot's effect, or persuade a funder with it: an evaluation methodologist
- The pilot involves medication, clinical care, children, or people who depend on the organization: an ethics reviewer, before the pilot, with a stopping rule for harm
- Refusals or dropout point to stigma, coercion, or community objection rather than logistics: a local qualitative researcher, before any amend decision

Bring them: the progression criteria, the sizing arithmetic, the main study's design, and interview notes.
