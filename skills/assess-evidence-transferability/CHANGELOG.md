# Changelog

## 0.5.1 - 2026-12-17
Published after review by an internal expert panel from The Agency Fund and Irrational Labs. The skill's instructions are unchanged.

## 0.5.0 - 2026-12-14
Talks with the user at a steadier pace, through the library's shared conversation standard (PR #54, Magda Bober): a plain opening with an everyday example, one question per reply, the answer first with the full working on request, and changes in rates written in percentage points. The first reply also says which version of the skill is running and when it was last updated. The method, evidence, and output template are unchanged. Edited with Claude.

## 0.4.0 - 2026-12-01
A run now says what it rests on as it starts: its main source, why the method helps, how settled the evidence is and where it comes from, and a link to the skill's page, where the method and its sources can be read. The instruction is a new line in the shared voice block. The Missing context test case checks the opening, and other checks are reworded or merged to fit it. Edited with Claude.

## 0.3.0 - 2026-11-11
Follows the conversational-voice standard. The assessment opens with a few plain sentences to the user (the verdict, the condition that decided it, and what it means for their number or plan), and its title asks in plain words whether the finding would hold in their setting, in place of "Transferability assessment"; the other labels were already plain. The output ends with next moves and their reasons, chosen from candidates listed in the closing, and the skill carries the shared voice block. The method and the five verdicts are unchanged. Edited with Claude.

## 0.2.0 - 2026-11-10
Rewritten to the November 2026 standard. Addresses expert review #14 (Kelly Zhang): the skill now reads the study and takes the estimate from its results, says when it read only the abstract, and answers "No evidence to assess" with the nearest related studies when no study tests the claim; a fifth test case reproduces the failure. The assessment follows Bates and Glennerster's four generalizability questions. The discounted effect range is gone; a planning number is the job of `estimate-expected-effect`. Rewritten with Claude.

## 0.1.0 - 2026-10-12
First draft. Drafted with Claude from a verified evidence dossier for Zezhen Wu's review; four evals; not yet reviewed.
