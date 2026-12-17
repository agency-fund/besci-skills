# Changelog

## 0.5.1 - 2026-12-17
Published after review by an internal expert panel from The Agency Fund and Irrational Labs. The skill's instructions are unchanged.

## 0.5.0 - 2026-12-14
Talks with the user at a steadier pace, through the library's shared conversation standard (PR #54, Magda Bober): a plain opening with an everyday example, one question per reply, the answer first with the full working on request, and changes in rates written in percentage points. The first reply also says which version of the skill is running and when it was last updated. The method, evidence, and output template are unchanged. Edited with Claude.

## 0.4.0 - 2026-12-01
A run now says what it rests on as it starts: its main source, why the method helps, how settled the evidence is and where it comes from, and a link to the skill's page, where the method and its sources can be read. The instruction is a new line in the shared voice block. The Missing context test case checks the opening, and other checks are reworded or merged to fit it. Edited with Claude.

## 0.3.0 - 2026-11-11
Follows the conversational-voice standard. The output opens with a few plain sentences to the user (the behavior chosen, the score that decided it, and which scores the audience could overturn), and its title names the behavior to target for the goal in place of "Target behavior brief". "Spillover" becomes "Spillover to other behaviors" and "APEASE concerns" becomes "Concerns about the chosen behavior (APEASE)". The output ends with next moves and their reasons, chosen from candidates listed in the closing, and the skill carries the shared voice block. The method is unchanged. Edited with Claude.

## 0.2.0 - 2026-11-10
Rewritten to the November 2026 standard, and now also does the job of `score-candidate-behaviors`, which is removed: candidates are scored on impact, likelihood of change, spillover, and measurability, each score labeled as data, audience input, or team guess, with APEASE kept as a screen on the selected behavior. Addresses expert review #12 (Temina Madon): the worked example no longer mentions who ported the skill, and code and prompt boxes on the site now wrap. Zezhen Wu added as co-author. Rewritten with Claude.

## 0.1.0 - 2026-10-08
Ported from Joe Speed's prototype (joe-speed/behavioural-skills, `key-behaviour-definer` v0.3.1, commit 68257d1) by Zezhen Wu on the authors' behalf. Restructured to this library's eight sections: added Before you start, How to do it, When to bring in a specialist, a replication note, and four evals; the worked example moved to `references/worked-example.md`; American spelling. Method content is the original authors'. Not yet reviewed.
