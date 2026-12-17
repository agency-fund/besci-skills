---
name: select-default-option
description: >-
  Use when people say they want something, it is available, and doing nothing
  leaves them without it: "nobody enrolls", "the form sits unsigned". Also use
  when a team wants to switch from opt-in to opt-out ("let's auto-enroll
  everyone"). Specifies the default, who it is for, how to opt out, and what
  to monitor. Do not use when the hassle is in the steps of a process; use
  audit-process-friction. Not for a restriction people choose for themselves;
  use design-commitment-device.
license: CC-BY-4.0
metadata:
  title: Choose what people get by default
  type: atomic
  stage: design
  version: "0.5.1"
  status: published
  reviewed_by: "Internal expert panel of The Agency Fund and Irrational Labs"
  authors: "Zezhen Wu"
  org: TAF
  tested_in: beyond-western-holds
  tags: "choice-architecture, defaults"
  consumes: "barrier-diagnosis"
  produces: "intervention-draft"
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.5.1, last updated 17 December 2026.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

## What it does

Specifies the option people receive when they take no action at one decision point.

**What this adds:** stops if the barrier is not inaction at a decision point; requires the default to serve the person who receives it and names who could be worse off; makes the designer say which mechanism the default relies on; fixes the opt-out as one free, visible step; and sets an opt-out rate at which the default is reviewed.

## When to use it

### Use it when
- A confirmed barrier is inaction at one decision point: people say they want the option, it is available, and doing nothing leaves them without it ("nobody enrolls", "the form sits unsigned")
- A team is about to switch a program from opt-in to opt-out
- A step already has a default, usually "nothing", and the team wants to check whether it serves the people who receive it

### Do not use it when
- The hassle is in the steps of a process (fields, documents, trips), which a default does not remove; use `audit-process-friction`
- People are to restrict their own future choices, such as a locked account they choose to open; use `design-commitment-device`

## Before you start

Ask these before producing the specification. Do not ask anything the user has already answered.

1. **Required.** The behavior (who, what, when) and the confirmed barrier, with the evidence that people want the option and are stopped by not acting.
2. **Required.** The decision point: what happens today to a person who does nothing, and who controls that setting.
3. **Required.** Whether the default would move money, medical treatment, or legal status.
4. Optional. Who could be worse off under the proposed default.
5. Optional. Whether a party the audience trusts stands behind the default.

If 1 or 2 is missing, ask and stop. If 3 is unclear, treat the default as one that moves money. If 4 is missing, list "who could be worse off" as the first open question. If 5 is missing, assume no trusted party.

## What it draws on

- Jachimowicz, J. M., Duncan, S., Weber, E. U., & Johnson, E. J. (2019). When and why defaults influence decisions: a meta-analysis of default effects. *Behavioural Public Policy*, 3(2), 159–186. https://doi.org/10.1017/bpp.2018.43 Supports: the mechanism line. The authors name three channels: endorsement (the default is read as a recommendation), endowment (it is seen as the status quo), and ease (staying with it takes less effort than switching).
- Blumenstock, J., Callen, M., & Ghani, T. (2018). Why do defaults affect behavior? Experimental evidence from Afghanistan. *American Economic Review*, 108(10), 2868–2901. https://doi.org/10.1257/aer.20171676 Supports: checking that the barrier is a decision people put off.
- Somville, V., & Vandewalle, L. (2018). Saving by default: Evidence from a field experiment in rural India. *American Economic Journal: Applied Economics*, 10(3), 39–66. https://doi.org/10.1257/app.20160547 Supports: monitoring after the default ends.

**Where the evidence comes from:** The meta-analysis records only whether each of its 58 data sets was run in the United States, which made no difference. Field trials in Afghanistan, India, and Malawi, all on savings, each found that a default raised participation or balances; in India the gain ended when the default did. Check locally who may set the default, whether that party is trusted, and whether people need the money or service at once.

**Replication status:** Replicated in direction, with very uneven size: nearly all the variation across the 58 data sets is real difference between studies, and two found the opposite effect.

## How to do it

1. **Check that the barrier is inaction at one decision point.** If it is cost, access, distrust, or the steps after the decision, say a default is the wrong tool and stop.
2. **Name the current default:** what happens today to a person who does nothing, and who controls it.
3. **Choose the default that serves the person receiving it**, and say who could be worse off. For an identifiable group that would be worse off, specify an active choice (the person must pick; nothing is pre-set) or a different default.
4. **Name the mechanism relied on**, endorsement, endowment, or ease, and the local fact that supports it. Do not rely on endorsement when no trusted party stands behind the default.
5. **Design the opt-out:** one step, no cost, no waiting period, shown in the same place the default is announced.
6. **Set the monitoring:** the opt-out rate above which the default is reviewed, how the team will learn whether people who stayed in are worse off, and what is checked when the default ends.
7. **Run the ethics check:** does it serve the chooser, are people told before it applies, and could it be read as the organization taking something? If it moves money, treatment, or legal status, name the specialist who must review it.
8. **State what the evidence supports:** the direction. Do not promise an effect size.

See `references/worked-example.md` for a complete run.

## Output template

```markdown
<Two or three plain sentences to the user: the default you propose and who gets something else, what makes it fair to the people who receive it, and whether a specialist must review it before any pilot.>

# What people get if they do nothing: <the decision point, in a few words>

**Behavior:** <who, what, when>
**Confirmed barrier:** <the evidence that people want the option and are stopped by not acting>
**Decision point:** <what happens today to a person who does nothing; who controls it>

## The default
- **Proposed default:** <the option a person gets by doing nothing>
- **Who receives it:** <the population or segment>
- **Who it is not for:** <who could be worse off, and the active choice or other default they get; or "none identified, see open questions">

## Why a default would work here
- **What it relies on:** <endorsement: it is read as a recommendation / endowment: it is seen as the status quo / ease: staying with it takes less effort than switching>
- **Why this setting supports it:** <the local fact>

## Opt-out
- **How:** <the one step>
- **Where it is shown:** <the same place as the default is announced>
- **Cost to the person:** <none; or state it and justify it>

## Monitoring
- **Review if opt-outs exceed:** <rate, and who reviews>
- **Are people who stayed in worse off?** <how the team will find out>
- **When the default ends:** <what is checked>

## Ethics check
- **Whose interest it serves:** <the person receiving it, and why>
- **Told before it applies:** <how>
- **Could it read as taking something:** <how that is avoided>
- **Specialist review:** <not needed / <who>, because it moves money, treatment, or legal status>

## What the evidence supports
<the direction, and the nearest field evidence with where it was run; no effect size promised>

## What to check before relying on this
- <the assumption most likely to be wrong>

## Where you could go from here
<One line saying the specification is done.>
<Two or three next moves that fit what this run found, each with why it would help and when it fits. Candidates:
- `audit-intervention-ethics`, when the default moves money, treatment, or legal status, or the person who sets it has a hold over the people it acts on
- `plan-prototype-test`, when a few people from the audience should see the announcement and the opt-out, to check they understand what will happen and how to say no
- `draft-lever-content`, when the announcement and the opt-out message still need writing
- `design-pilot-feasibility-study`, once the default is reviewed, when the question is whether the people who control the setting can run it and the opt-out at small scale
- the people from the group who could be worse off, when nobody has asked them how they would read the default>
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

- **A default that serves the program.** Default enrollment in a fee-bearing product or a data-sharing consent uses people's inaction against them. If the honest answer to "who is this default for?" is the organization, refuse and say why.
- **Opt-out in name only.** An opt-out that needs a visit, a form, or a word with a supervisor keeps in people who would leave, and the participation figure then means nothing.
- **Quoting the pooled effect as a forecast.** The average hides studies with no effect and two with the opposite effect.

## When to bring in a specialist

Tell the user to consult the relevant specialist before any pilot when:
- The default moves money (a deduction, a contribution rate, a fee): a financial-services compliance lead checks the opt-out and the disclosure
- The default sets medical treatment or testing: a clinician confirms it is appropriate for everyone who receives it and that opting out is safe
- The default changes legal status or consent (data sharing, enrollment with obligations): a lawyer confirms that consent by inaction is valid in that jurisdiction

Bring them: the specification, the list of who could be worse off, and the opt-out design.
