---
name: draft-sifa-declaration
description: >-
  Use when a report, paper, design, or other piece of work is being finished
  and the team must say how people and AI tools each contributed, or when a
  journal, funder, or policy asks for an AI-use disclosure and the current
  answer is "we used ChatGPT a bit". Writes a sIfA statement: for each
  contributor role, who did the work, which AI tool helped, how, and how
  much. Do not use to examine the team's beliefs about its audience; use
  audit-researcher-bias. Not for ruling on whether the AI use is allowed.
license: CC-BY-4.0
metadata:
  title: Write an AI-use disclosure statement
  type: atomic
  stage: implement
  version: "0.5.1"
  status: published
  reviewed_by: "Internal expert panel of The Agency Fund and Irrational Labs"
  authors: "Joe Speed, Zezhen Wu"
  org: IL
  tested_in: not-applicable
  tags: "research-transparency, credit, ai-disclosure"
  consumes: "ai-use-account"
  produces: "sifa-declaration"
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.5.1, last updated 17 December 2026.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

## What it does

Turns a team's account of how a piece of work was made into a sIfA, Busara's role-by-role statement of where AI tools took part.

**What this adds:** walks all fourteen CRediT roles, asking about uses teams drop; records each person's level and AI use per role on sIfA's 0 to 2 scale; rates a 2 whenever a tool produced the first version; never lists a tool as a contributor; and labels the account self-reported.

sIfA (Statement of Intellectual Fellowship and Accountability) is built on CRediT, the Contributor Roles Taxonomy: fourteen kinds of contribution to research.

## When to use it

### Use it when
- A report, paper, or design is being finished and the team must disclose where AI tools were involved
- A journal, funder, or policy asks for an AI-use disclosure and the current answer is one vague paragraph
- A project is starting and the team wants to record AI use as the work goes

### Do not use it when
- The team wants to examine its beliefs about its audience before research; use `audit-researcher-bias`
- The question is whether the AI use is allowed under a policy; the venue rules on that
- The subject is an AI product the team built; use `choose-ai-eval-level`

## Before you start

Ask these before producing the statement. Do not ask anything the user has already answered.

1. **Required.** The work: its title, type, and the people accountable for it.
2. **Required.** Who did each part, at what level, and which AI tools (name, provider, version) were used where, for what, and why, with any chat logs kept. Ask about grammar passes, debugged code, chart drafts, literature searches, translation.
3. **Required.** Anything the team is unsure whether to disclose; it goes in the table.

If 1 or 2 is missing, ask and stop. If 3 is "nothing", ask once about review and editing, visualization, software, and data curation. Date it today and use CRediT unless told otherwise.

## What it draws on

- Saleh, E., & Schomerus, M. (2026). *The sIfA tool for a Statement of Intellectual Fellowship and Accountability: An invitation to reflect on how humans and AI interact in producing knowledge* (Groundwork No. 32). Busara. https://doi.org/10.62372/IUPB2137 Supports: the entries for each person in each role (level, tool, how and why, audit trail, extent from 0 to 2) and the statement of responsibility.
- Schomerus, M. (2026). *sIfA Tool — Statement of Intellectual Fellowship and Accountability* (Version 1.4.1) [Computer software]. Busara. https://doi.org/10.5281/zenodo.20285993 Supports: the table's columns, the generative or non-generative label, and the rules on levels.
- NISO (2022). *ANSI/NISO Z39.104-2022, CRediT, Contributor Roles Taxonomy*. https://www.niso.org/publications/z39104-2022-credit Supports: the fourteen roles.

The fixed rule for a 2, the roles-not-performed list, and the self-report line are this skill's own.

**Where the evidence comes from:** The method makes no claim about how people behave. sIfA comes from Busara, in Nairobi; CRediT comes from scholarly publishing and assumes a research article, so for other work sIfA allows a team's own role list.

**Replication status:** Not applicable. No study has tested whether teams fill in sIfA completely or alike; its authors note it "does not in itself change" the incentive not to disclose.

## How to do it

1. **Write the header:** the work, the people accountable, every AI tool used (name, provider, version) or "none", and the basis line: self-reported by the authors on the date, not an audit.
2. **Walk all fourteen roles.** A role with any AI use appears, however trivial the team thinks it; a grammar pass is AI use in Writing – review & editing. List roles nobody performed, with the reason, so an omission reads as a decision.
3. **Name the people in each role, each with a level** (Sole, Lead, Equal, Support): no one beside a Sole, only Support beside a Lead, all Equal if any is Equal, at least one Lead, Equal, or Sole overall. A tool is never a contributor (this skill's rule).
4. **Record each person's AI use in each role:** the tool; what it did, what the person did with its output, and why; generative (new content) or non-generative (improving existing content); and the audit trail, a link to prompts or chat logs, or "none kept".
5. **Rate each person's extent:** 0 none, 1 some, 2 extensive. sIfA leaves this to the authors and lists signs of substantial use: AI made decisions affecting results, or generated or analyzed content, data, or images. Fixed rule: a tool that produced the first version of the person's work makes it a 2, however heavily edited.
6. **Test each entry:** could a skeptical reader tell what the tool produced from what the people produced? "AI was used responsibly" fails.
7. **Close with sIfA's accountability statement, verbatim,** then the CRediT attribution and the sIfA citation; the sIfA tool can draw the figure from these entries.
8. **If asked to shape the statement to pass a policy,** record what happened anyway; the venue decides whether it passes.

See `references/worked-example.md` for a complete run.

## Output template

```markdown
<Two or three plain sentences to the user: which roles had the most AI use and any rating of 2 that may surprise them, that the statement is self-reported rather than checked, and that it runs from the title to the sIfA citation, ready to paste.>

# AI-use statement (sIfA): <work title>

**People accountable for this work:** <names>
**AI tools used anywhere in the work:** <name, provider, version; one per line; or "none">
**Basis:** Self-reported by the authors on <date>. A disclosure, not an external audit.

## Role by role
| CRediT role | Performed by (level) | AI tool | How AI was used, and why | Generative or non-generative | Audit trail | Extent (0–2) |
|---|---|---|---|---|---|---|
| <role> | <name (Sole / Lead / Equal / Support)> | <tool and version, or "none"> | <what the tool did; what the person did with it; why> | <generative / non-generative / n/a> | <link, or "none kept"> | <0 / 1 / 2> |

<one row per person per role>

## Roles not performed
- <role>: <why it does not apply to this work>

## Accountability
After using any tools or services, the author(s) reviewed and edited the content as needed and take(s) full responsibility for the content of the publication.

Contributor roles are based on the Contributor Role Taxonomy (CRediT). More info at https://credit.niso.org. This statement follows the sIfA format: Schomerus, M. (2026). sIfA Tool — Statement of Intellectual Fellowship and Accountability (Version <version>) [Computer software]. Busara. https://doi.org/10.5281/zenodo.20285993

## Where you could go from here
<One line saying the statement is done.>
<Two or three next moves that fit what this run found, each with why it would help and when it fits. Candidates:
- each person named in the table, reading their own rows, when the account came from one member of the team
- the venue's editor or the organization's research-integrity officer, with the statement and the policy text, when the venue has an AI-use policy or a role is rated 2
- the chat logs, saved where the audit-trail column points, when any row says "none kept"
- a running table started on the first day of the next project, when uses had to be pieced together from memory
- `choose-ai-eval-level`, when the account shows the AI tool is part of a product or program the team runs, and the question becomes whether it works>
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

- **Rating by comfort.** Heavy first-drafting is rated 1 because 2 feels like an admission, or every role gets a 1 and the same reassuring note. Small honest ratings make the large ones credible.
- **Reconstructing at the end.** From memory, the statement misses the grammar pass, the debugged script, the translated quote; sIfA's authors recommend starting it with the project.
- **Mistaking self-report for verification.** A team that leaves out a tool gets a clean-looking statement that nothing here can catch, which is why the basis line stays.

## When to bring in a specialist

Tell the user to take the question to the venue's editor, the organization's research-integrity officer, or counsel when:
- The question is whether the AI use is acceptable under a policy; the statement is the input to that ruling
- Contributors disagree about who performed a role or who is an author; CRediT does not settle authorship
- AI tools processed confidential, participant, or third-party material; consent, data protection, and copyright go beyond disclosure, to counsel or a data-protection officer

Bring them: the statement, the team's raw account, and the policy text.
