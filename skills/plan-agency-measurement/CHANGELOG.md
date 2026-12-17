# Changelog

## 0.5.1 - 2026-12-17
Published after review by an internal expert panel from The Agency Fund and Irrational Labs. The skill's instructions are unchanged.

## 0.5.0 - 2026-12-14
Talks with the user at a steadier pace, through the library's shared conversation standard (PR #54, Magda Bober): a plain opening with an everyday example, one question per reply, the answer first with the full working on request, and changes in rates written in percentage points. The first reply also says which version of the skill is running and when it was last updated. The method, evidence, and output template are unchanged. Edited with Claude.

## 0.4.0 - 2026-12-01
A run now says what it rests on as it starts: its main source, why the method helps, how settled the evidence is and where it comes from, and a link to the skill's page, where the method and its sources can be read. The instruction is a new line in the shared voice block. The Missing context test case checks the opening. Edited with Claude.

## 0.3.0 - 2026-11-11
Follows the conversational-voice standard. The plan opens with a few plain sentences to the user (how many focus cells have measures, what should not go ahead as proposed, and how much testing the claim needs), and "In no cell" becomes "Tracked, but not a measure of agency". "What to find out next" stays, as the list of open questions with search queries. The output ends with next moves and their reasons, chosen from candidates listed in the closing, and the skill carries the shared voice block. The method is unchanged. Edited with Claude.

## 0.2.0 - 2026-11-11
Rewritten to the November 2026 standard, at about half its earlier length, with the method kept: an on- and an off-platform measure for each focus cell of the 2x2 agency framework, items quoted only from an opened source, and testing sized to the claim. Every citation was rechecked against its record and abstract: the playbook is now credited to its authors, the AI dependence scale is reported from university students rather than Peruvian medical students, quoted items and figures that could not be confirmed were removed, and evidence on agency scales in six African countries and on decision-making questions in Ecuador, Uganda, and Yemen was added. The research queries now sit in `measurement-options.md`, the evidence notes became `evidence.md`, and the test cases are the four named ones. Rewritten with Claude.

## 0.1.0 - 2026-10-12
First draft. Drafted with Claude for Zezhen Wu's review from the blog post "Measuring agency in a digital context" (Wu, Goldberg & Xu, The Agency Fund and Google Jigsaw, 2026), the earlier `ask-agency-measurement` skill in agency-fund/taf-skills, and a literature check of the blog's sources plus related work on agency measurement, reliance on AI, and LLM-based measurement. Reworked before first commit in an author interview with besci-skill-creator: defining agency moved to the new `define-agency-construct`; this skill now takes a definition placed on the 2x2 agency framework, maps on- and off-platform measures onto it, gives each measure its instrument, items (searched or drafted and labeled), source, evidence base, form, and manifestation, and ends with next steps for research, adaptation, testing, and interpretation. Six evals; not yet reviewed.
