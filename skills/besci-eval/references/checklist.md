# Manual validation checklist

Use when the validator script cannot run. Each line mirrors a rule in `scripts/besci_validate.py`; the code in brackets is what the script would report. The list is for an atomic skill. A supporting skill is checked on "Frontmatter", the file limits, its changelog, and its version line only, and a meta-skill on "Frontmatter", the file limits, and "Meta-skills" at the end.

## Folder and files
- [ ] Folder name is kebab-case, 1 to 64 characters, no leading, trailing, or double hyphens, and equals `name` in the frontmatter. [E003, E004]
- [ ] For atomic skills, the name starts with a verb from the taxonomy's list (define, decompose, draft, design, measure, map, score, select, adjust, analyze, assess, audit, build, choose, cluster, compare, diagnose, estimate, evaluate, find, generate, identify, plan, prioritize, propose, review, simulate, specify, summarize, synthesize, test, translate, validate, write). [E005]
- [ ] `SKILL.md`, `evals/evals.json`, and `CHANGELOG.md` exist. No `README.md` in the folder. [E001, E029, E030, W033]
- [ ] Atomic skills have `references/worked-example.md` (headings: The request; The output) and `references/evidence.md` (headings: Sources; Where it has been tested; Replication; What to check locally). [E045, W046]
- [ ] Neither `SKILL.md` nor a reference file says how the skill was drafted or checked; that goes in `CHANGELOG.md`. [W050]
- [ ] Only allowed file types; nothing over 2 MB; folder under 10 MB. [E034]
- [ ] Every `references/`, `scripts/`, or `assets/` path mentioned in SKILL.md exists. [E032]
- [ ] SKILL.md is under 500 lines, and about 1,000 words not counting the output template. [W031, W043]

## Frontmatter
- [ ] Only these top-level keys: name, description, license, compatibility, allowed-tools, metadata. [E035]
- [ ] `description` is 1 to 1024 characters (aim for about 500, no citations), has no `<` or `>`, contains a "use when" clause and a "do not use when" clause. [E006, E007, E008, W044]
- [ ] `license` is CC-BY-4.0 (or MIT for code-only skills). [E009]
- [ ] `metadata` has type, stage, version, status, authors, org, all as plain strings. [E010]
- [ ] type is atomic, meta, or supporting; an atomic skill's stage is one of the seven, and a meta-skill or supporting skill declares `other`; version is quoted semver; status is draft, published, or deprecated. [E011, E012, E013, E014, E015]
- [ ] Atomic skills have `tested_in` set to one of: beyond-western-holds, beyond-western-differs, mainly-western, not-applicable. [E018, E040]
- [ ] `consumes` and `produces` use ids from the taxonomy's io types. Atomic skills name exactly one `produces`; `consumes` lists only the inputs the skill cannot run without. [W019, E049]

## Body
- [ ] Exactly these level-2 headings, in this order: What it does; When to use it; Before you start; What it draws on; How to do it; Output template; Where it goes wrong; When to bring in a specialist. [E020, E021]
- [ ] No section is empty. [E022]
- [ ] Only "Before you start" and "When to bring in a specialist" may read "Not applicable: <reason>", and the reason is a real sentence. [E023]
- [ ] First sentence of "What it does" has no "and", and the section has a line starting `**What this adds:**`. [W024, E041]
- [ ] "When to use it" has `### Use it when` with at least three bullets and `### Do not use it when` with at least two. [E025, E026]
- [ ] "What it draws on" has at least one real citation (year, DOI, or URL), a note starting `**Where the evidence comes from:**`, and a note starting `**Replication status:**`. [W027, E042]
- [ ] "Before you start" asks for each input by what it is, not by the skill that made it. [W051]
- [ ] Every skill or workflow named anywhere in SKILL.md exists in the library. [E056]
- [ ] "Output template" contains a fenced code block. [W028]
- [ ] "Output template" holds the opening (bold title, a generic everyday example, why it matters, steps with reasons), the short answer (what was asked for, why, next step, offer of the full working), and the full working.
- [ ] "Before you start" writes out the lettered choices for its questions and starts with what the team already has.
- [ ] The full working opens with a plain lead-in, uses labels a program designer would use, and ends with a "Where you could go from here" closing: two or three next moves with reasons, and questions the user could ask next. [E054]
- [ ] No "Next action", "Check first", or "Next steps" line in the template. [E055]
- [ ] After the template, the "Output template" section carries the shared voice block between the markers, identical to `template/shared/voice.md`. [E053; check_sync]
- [ ] The closing's placeholder lists candidate next moves, each with the condition under which it fits, including one step outside the library.

Codes E040 to E049 and E053 to E056 are errors, except the warnings W043, W044, and W046; W050 to W052 are warnings too.

## Evals and changelog
- [ ] `evals.json` has `skill_name` equal to the name, and each case has id, prompt, expected_output. [E029]
- [ ] Atomic skills have four cases named, in order, Full run, Missing context, Near the escalation point, Wrong skill; any later case is named "From an expert review #<issue>". [E047]
- [ ] Each case has three to six assertions and a one-sentence expected_output. [E048, W052]
- [ ] `CHANGELOG.md` top entry is `## <version> - <date>` matching `metadata.version`. [E030]
- [ ] Right after the frontmatter, `SKILL.md` carries the version line between its markers, with the version and the date of the top changelog entry (`Version 0.2.0, last updated 10 November 2026.`); `scripts/check_sync.py --fix` writes it. Applies to every skill, meta-skills and supporting skills included. [E057]

## Meta-skills
A meta-skill's body takes any shape, so "Body" above does not apply to it, and neither do the four named cases, the reference files, or `tested_in`.
- [ ] The body opens with a paragraph that says what the skill does.
- [ ] `evals.json` has `skill_name` equal to the name and at least one case with id, prompt, expected_output. [E029]
- [ ] `CHANGELOG.md` top entry matches `metadata.version`. [E030]
- [ ] `SKILL.md` carries the version line right after the frontmatter. [E057]
- [ ] Every skill or workflow named in SKILL.md exists in the library. [E056]
