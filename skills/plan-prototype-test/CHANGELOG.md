# Changelog

## 0.4.1 - 2026-12-17
Published after review by an internal expert panel from The Agency Fund and Irrational Labs. The skill's instructions are unchanged.

## 0.4.0 - 2026-12-14
Talks with the user at a steadier pace, through the library's shared conversation standard (PR #54, Magda Bober): a plain opening with an everyday example, one question per reply, the answer first with the full working on request, and changes in rates written in percentage points. The first reply also says which version of the skill is running and when it was last updated. The method, evidence, and output template are unchanged. Edited with Claude.

## 0.3.0 - 2026-12-01
A run now says what it rests on as it starts: its main source, why the method helps, how settled the evidence is and where it comes from, and a link to the skill's page, where the method and its sources can be read. The instruction is a new line in the shared voice block. The Missing context test case checks the opening. Edited with Claude.

## 0.2.0 - 2026-11-11
Follows the conversational-voice standard. The output opens with a few plain sentences to the user (who tries the draft and how, what the test most needs to find out, and that it cannot show whether behavior changes), is titled "Trying <the draft> with a few people before the pilot" instead of "Prototype test plan", and "Decision this test feeds" becomes "What the team will decide with it". The output ends with next moves and their reasons, chosen from candidates listed in the closing, and the skill carries the shared voice block. The method is unchanged. Edited with Claude.

## 0.1.0 - 2026-11-11
New skill. It plans a test of a draft intervention with a few people from the audience before any pilot. It replaces `plan-trials-of-improved-practices` and keeps that method as one option, the home trial, described in `references/trials-of-improved-practices.md`. Written with Claude.
