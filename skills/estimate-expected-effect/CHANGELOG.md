# Changelog

## 0.6.1 - 2026-12-17
Published after review by an internal expert panel from The Agency Fund and Irrational Labs. The skill's instructions are unchanged.

## 0.6.0 - 2026-12-14
Talks with the user at a steadier pace, through the library's shared conversation standard (PR #54, Magda Bober): a plain opening with an everyday example, one question per reply, the answer first with the full working on request, and changes in rates written in percentage points. The first reply also says which version of the skill is running and when it was last updated. The method, evidence, and output template are unchanged. Edited with Claude.

## 0.5.0 - 2026-12-11
Paced for program teams without a statistics background, after a live run with one. The first reply is a short opening that explains what an effect size is with a worked example ("10 in 100 to 12 in 100"), why planning on too big a number makes a test too small, and the four steps to a best-informed guess. Questions come one per reply, each set apart with a divider and a bold **Question** line, with lettered choices. The skill now starts from all of the team's past tests of this kind, including the ones that did not work, and always searches for published estimates itself rather than requiring studies in hand; the team's own results are labelled like any other estimate (all their tests are unselected; one picked test or pilot is a published field trial). When the user's notes hold the inputs, it confirms them first, then asks only what is missing. Tests with several versions get one estimate per version against the control, and the smallest names the sample size to check. The answer is a short labelled block (Plan on, in percentage points with the from and to rates; Why this number; Next), with the full working on request. The method, the evidence, and "Where it goes wrong" are unchanged. The Full run test case asks for the full working and checks the labelled short answer comes first; the Missing context case checks the team's own results are asked for first. Edited with Claude.

## 0.4.0 - 2026-12-01
A run now says what it rests on as it starts: its main source, why the method helps, how settled the evidence is and where it comes from, and a link to the skill's page, where the method and its sources can be read. The instruction is a new line in the shared voice block. The Missing context test case checks the opening. Edited with Claude.

## 0.3.0 - 2026-11-11
Follows the conversational-voice standard. The output opens with a few plain sentences to the user (the effect to plan on, the correction that moved the numbers most, and how it compares with the published figure) and is titled "What effect to plan for" instead of "Effect-size benchmark". "Estimates read" is "The estimates, as read", the "Label" column is "Kind of estimate", and selective publication, take-up, and SD are glossed where they appear. The output ends with next moves and their reasons, chosen from candidates listed in the closing, and the skill carries the shared voice block. The method is unchanged. Edited with Claude.

## 0.2.0 - 2026-11-11
Rewritten to the November 2026 standard. The skill now reads the studies it is given under the shared citation rules, labels each estimate by how it was selected, and sets the low end from unselected results or at one sixth of the high end, the ratio in DellaVigna and Linos (2022); the bias-adjusted nudge figures were corrected against Maier et al. and Szaszi et al., and the laboratory-to-field gap is now attributed as Ferraro and Tracy do. `tested_in` comes from a new scan that found the same direction in low- and middle-income settings. Rewritten with Claude.

## 0.1.0 - 2026-10-12
First draft. Drafted with Claude from a verified evidence dossier for Zezhen Wu's review; four evals; not yet reviewed.
