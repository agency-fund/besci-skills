# Changelog

## 0.5.1 - 2026-12-17
Published after review by an internal expert panel from The Agency Fund and Irrational Labs. The skill's instructions are unchanged.

## 0.5.0 - 2026-12-14
Talks with the user at a steadier pace, through the library's shared conversation standard (PR #54, Magda Bober): a plain opening with an everyday example, one question per reply, the answer first with the full working on request, and changes in rates written in percentage points. The first reply also says which version of the skill is running and when it was last updated. The method, evidence, and output template are unchanged. Edited with Claude.

## 0.4.0 - 2026-12-01
A run now says what it rests on as it starts: its main source, why the method helps, how settled the evidence is and where it comes from, and a link to the skill's page, where the method and its sources can be read. The instruction is a new line in the shared voice block. The Missing context test case checks the opening, and other checks are reworded or merged to fit it. Edited with Claude.

## 0.3.0 - 2026-11-11
Follows the conversational-voice standard. The brief opens with a few plain sentences to the user (who the program really reaches, where and when they decide, and the assumption most likely to be wrong), and its title names the group; the labels were already plain. The output ends with next moves and their reasons, chosen from candidates listed in the closing, and the skill carries the shared voice block. The method is unchanged. Edited with Claude.

## 0.2.0 - 2026-11-11
Rewritten to the November 2026 standard, at a little over half its earlier length. The sources are now the Busara toolkit, the Designing for Behavior Change field guide, and Henrich, Heine and Norenzayan (2010), each checked; EAST, Contextual Design, and Datta and Mullainathan were dropped because the rewrite could not confirm what the earlier version credited to them. The check for assumptions carried over from wealthy Western settings is kept, in plain words, with "who decides" as its own line. Zezhen Wu added as co-author. Rewritten with Claude.

## 0.1.0 - 2026-10-08
Ported from Joe Speed's prototype (joe-speed/behavioural-skills, `context-and-audience-mapper` v0.2.1, commit 68257d1) by Zezhen Wu on Joe's behalf. Restructured to this library's eight sections: added Before you start, How to do it, When to bring in a specialist, a replication note, and four evals; the worked example moved to `references/worked-example.md`; American spelling. Method content is Joe's. Not yet reviewed.
