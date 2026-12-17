# Changelog

## 0.6.1 - 2026-12-17
Published after review by an internal expert panel from The Agency Fund and Irrational Labs. The skill's instructions are unchanged.

## 0.6.0 - 2026-12-14
Talks with the user at a steadier pace, through the library's shared conversation standard (PR #54, Magda Bober): a plain opening with an everyday example, one question per reply, the answer first with the full working on request, and changes in rates written in percentage points. The first reply also says which version of the skill is running and when it was last updated. The method, evidence, and output template are unchanged. Edited with Claude.

## 0.5.0 - 2026-12-14
Addresses expert review #41 (Magda Bober): a shorter answer without jargon, assumptions confirmed before designing, and program changes raised as decisions for the owner. The run opens with a short plain opening and asks one question per reply. Before designing, it plays back what it took or assumed, and never assumes the survey languages. A new step raises any change to the program itself, such as pausing related messages, as a question for the owner. The answer leads with go or no-go, the likeliest failure, a cheaper option to try first, and one next step, in plain words; the full design comes on request. A test case "From an expert review #41" reproduces the review. The method is unchanged. Edited with Claude.

## 0.4.0 - 2026-12-01
A run now says what it rests on as it starts: its main source, why the method helps, how settled the evidence is and where it comes from, and a link to the skill's page, where the method and its sources can be read. The instruction is a new line in the shared voice block. The Missing context test case checks the opening. Edited with Claude.

## 0.3.0 - 2026-11-11
Follows the conversational-voice standard. The design opens with a few plain sentences to the user (whether a list experiment is worth it at this sample, the likeliest way it fails here, and that it gives a share for the group, never for a person); "Respondents and mode" becomes "Respondents and how they are surveyed", control statements are glossed as the harmless ones, and the design-effect test is glossed with the question it answers. The output ends with next moves and their reasons, chosen from candidates listed in the closing, and the skill carries the shared voice block. The method is unchanged. Edited with Claude.

## 0.2.0 - 2026-11-11
Rewritten to the November 2026 standard, at about half its earlier length. The go or no-go step now uses thresholds read in the 2020 meta-analysis (about 14 times the variance of a direct question; the under-reporting needed at 1,000 and 2,000 respondents), where the earlier draft said only "a multiple". Field studies from Nicaragua, Senegal, Nigeria, Peru, South Africa, Kenya, and Zambia were added, and the unsourced rules on item topic and item position were dropped. Rewritten with Claude.

## 0.1.0 - 2026-10-12
First draft. Drafted with Claude from a verified evidence dossier for Zezhen Wu's review; four evals; not yet reviewed.
