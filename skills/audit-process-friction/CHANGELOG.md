# Changelog

## 0.6.1 - 2026-12-17
Published after review by an internal expert panel from The Agency Fund and Irrational Labs. The skill's instructions are unchanged.

## 0.6.0 - 2026-12-14
Talks with the user at a steadier pace, through the library's shared conversation standard (PR #54, Magda Bober): a plain opening with an everyday example, one question per reply, the answer first with the full working on request, and changes in rates written in percentage points. The first reply also says which version of the skill is running and when it was last updated. The method, evidence, and output template are unchanged. Edited with Claude.

## 0.5.0 - 2026-12-14
Addresses expert review #40 (Magda Bober): fewer questions up front, confirm the steps before auditing, and a lighter answer. The run opens with a short plain opening, then asks one question per reply, starting with the behavior alone. The process can be walked through one step at a time, pasted, or described in one go (dictation suggested). The steps are played back as a numbered list for the user to confirm before the audit, since staff descriptions are often out of date. The answer leads with the plain opening, the top three changes, and one next step; the full step log comes on request. A test case "From an expert review #40" reproduces the review. The method is unchanged. Edited with Claude.

## 0.4.0 - 2026-12-01
A run now says what it rests on as it starts: its main source, why the method helps, how settled the evidence is and where it comes from, and a link to the skill's page, where the method and its sources can be read. The instruction is a new line in the shared voice block. The Missing context test case checks the opening. Edited with Claude.

## 0.3.0 - 2026-11-11
Follows the conversational-voice standard. The audit opens with a few plain sentences to the user (what finishing costs one person, where people are lost, which change heads the list), takes a plain title ("What it takes to <finish the process>, step by step" for "Process friction audit"), and names its step-log columns by what they hold ("Keep, remove, move, or check" for "Tag", "Why" for "Reason for the tag", "People in → out" for "In → out"). The output ends with next moves and their reasons, chosen from candidates listed in the closing, and the skill carries the shared voice block. The method is unchanged. Edited with Claude.

## 0.2.0 - 2026-11-11
Rewritten to the November 2026 standard, about 40% shorter. The steps are now tagged keep, remove, move, or check, and the audit records who is lost at each step. The evidence was rechecked against each source: Sunstein's article is dated 2022 with its volume and pages, the Kenya figures and the discount on published effects are gone, and studies from Morocco, Indonesia, and South Africa were added. Rewritten with Claude.

## 0.1.0 - 2026-10-12
First draft. Drafted with Claude from a verified evidence dossier for Zezhen Wu's review; four evals; not yet reviewed.
