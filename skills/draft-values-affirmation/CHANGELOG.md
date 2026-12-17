# Changelog

## 0.5.1 - 2026-12-17
Published after review by an internal expert panel from The Agency Fund and Irrational Labs. The skill's instructions are unchanged.

## 0.5.0 - 2026-12-14
Talks with the user at a steadier pace, through the library's shared conversation standard (PR #54, Magda Bober): a plain opening with an everyday example, one question per reply, the answer first with the full working on request, and changes in rates written in percentage points. The first reply also says which version of the skill is running and when it was last updated. The method, evidence, and output template are unchanged. Edited with Claude.

## 0.4.0 - 2026-12-01
A run now says what it rests on as it starts: its main source, why the method helps, how settled the evidence is and where it comes from, and a link to the skill's page, where the method and its sources can be read. The instruction is a new line in the shared voice block. The Missing context test case checks the opening. Edited with Claude.

## 0.3.0 - 2026-11-11
Follows the conversational-voice standard. "Before you start" now says the questions come before the exercise, not before any reply. The output opens with a few plain sentences to the user (whether the setting passed the check, when and how people do the exercise, and whether the value list still needs confirming), is titled "Values affirmation for <the people>: a short private writing exercise", and uses plain labels: "Who, and what they feel judged about" for "People and threat", "Does the setting give the exercise something to work with?" for "What the setting offers (gate)", with a yes or no verdict, and "What trials found" for "The record". The output ends with next moves and their reasons, chosen from candidates listed in the closing, and the skill carries the shared voice block. The method is unchanged. Edited with Claude.

## 0.2.0 - 2026-11-11
Rewritten to the November 2026 standard, at about half its earlier length. The exercise is now drafted only after a check that the barrier is not practical and that the setting offers something to gain; the delivery notes add privacy and the rule that the exercise is never announced as help, and the warning about over-frequent use becomes a rule to repeat only before a later stressful moment, because no source for a reversed effect was found. The evidence was rechecked against each source: the author list of the replication study was corrected, a citation that did not support its sentence was removed, and trials from China, Senegal, and Kenya were added. Zezhen Wu added as co-author. Rewritten with Claude.

## 0.1.0 - 2026-10-08
Ported from Joe Speed's prototype (joe-speed/behavioural-skills, `values-affirmation-drafter` v0.2.1, commit 68257d1) by Zezhen Wu on Joe's behalf. Restructured to this library's eight sections: added Before you start, How to do it, When to bring in a specialist, a replication note, and four evals; the worked example moved to `references/worked-example.md`; American spelling. Method content is the original author's. Not yet reviewed.
