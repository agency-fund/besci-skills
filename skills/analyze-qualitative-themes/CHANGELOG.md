# Changelog

## 0.3.1 - 2026-12-17
Published after review by an internal expert panel from The Agency Fund and Irrational Labs. The skill's instructions are unchanged.

## 0.3.0 - 2026-12-14
Talks with the user at a steadier pace, through the library's shared conversation standard (PR #54, Magda Bober): a plain opening with an everyday example, one question per reply, the answer first with the full working on request, and changes in rates written in percentage points. The first reply also says which version of the skill is running and when it was last updated. The method, evidence, and output template are unchanged. Edited with Claude.

## 0.2.0 - 2026-12-01
A run now says what it rests on as it starts: its main source, why the method helps, how settled the evidence is and where it comes from, and a link to the skill's page, where the method and its sources can be read. The instruction is a new line in the shared voice block. The Missing context test case checks the opening, and other checks are reworded or merged to fit it. Edited with Claude.

## 0.1.0 - 2026-11-24
First version. Runs the six phases of Braun and Clarke (2006) with AI agents, either with the researcher deciding at three checkpoints or on its own, and tells the user at the start that the method's authors reject generative AI for reflexive thematic analysis (Jowsey et al., 2026). Three scripts ship with it: `check_extracts.py` (every extract and report quote against the data), `draw_map.py` (the thematic map as PNG, SVG, and Mermaid), and `build_report.py` (the report as an APA-style Word file). Written from the two method papers; sources were confirmed against Crossref records and the pages themselves, and each entry in `references/evidence.md` says how much of the source was read. Drafted with Claude.
