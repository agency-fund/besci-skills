# Changelog

## 0.5.1 - 2026-12-17
Published after review by an internal expert panel from The Agency Fund and Irrational Labs. The skill's instructions are unchanged.

## 0.5.0 - 2026-12-14
Talks with the user at a steadier pace, through the library's shared conversation standard (PR #54, Magda Bober): a plain opening with an everyday example, one question per reply, the answer first with the full working on request, and changes in rates written in percentage points. The first reply also says which version of the skill is running and when it was last updated. The method, evidence, and output template are unchanged. Edited with Claude.

## 0.4.0 - 2026-12-01
A run now says what it rests on as it starts: its main source, why the method helps, how settled the evidence is and where it comes from, and a link to the skill's page, where the method and its sources can be read. The instruction is a new line in the shared voice block. The Missing context test case checks the opening, and other checks are reworded or merged to fit it. Edited with Claude.

## 0.3.0 - 2026-11-11
Follows the conversational-voice standard. A question such as "how do I know if this is ethical?" is answered before the review is offered. The review opens with a few plain sentences (the verdict, what decided it, and that the decision stays with the team), asks its two classifying questions in plain words ("Can people tell they are being influenced?", "Can the least powerful person decline it?"), and names each check by what it asks. It ends with next moves and their reasons, chosen from candidates listed in the closing, and carries the shared voice block. The method and the verdict rules are unchanged. Edited with Claude.

## 0.2.0 - 2026-11-11
Rewritten to the November 2026 standard, at a little over half its earlier length. The review now starts from the OECD toolkit's two questions (can people tell they are being influenced, and can they avoid it) and its rule for each of the four types, read from the toolkit itself; the six checks and the verdict follow. Sources that were cited without having been read were rechecked: the dark-pattern studies and the notes on shrinking effect sizes are gone, and the rest are marked with how much of each was read. The output is a new type, `ethics-review`. Rewritten with Claude.

## 0.1.0 - 2026-10-12
First draft. Drafted with Claude from a verified evidence dossier for Zezhen Wu's review; four evals; not yet reviewed.
