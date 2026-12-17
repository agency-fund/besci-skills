# Changelog

## 0.8.1 - 2026-12-17
Published after review by an internal expert panel from The Agency Fund and Irrational Labs. The skill's instructions are unchanged.

## 0.8.0 - 2026-12-14
The first reply says which version of the navigator is running and when it was last updated, through the version line every library skill now carries. Edited with Claude.

## 0.7.0 - 2026-12-08
Addresses expert review #51. Paces the interview for busy program staff, many reading in a second language. Changes come from live tests with program teams and two test runs (a maternal-health messaging program and a rural savings group). Edited with Claude.

- Three visible steps: your materials, a few questions, where to start.
- Step 1 is its own step. The navigator offers, unprompted, to search the tools it can reach (Slack, Google Drive, email, meeting notes, past chats, project files), searches once the person agrees, and reports what it learned rather than a file list. Material from other programs or organizations is not shared without asking.
- Step 2 asks only what the materials do not answer, one question per reply, with a progress marker, plain branch labels, and lettered choices. Every reply links the last answer to the next question.
- No recommended answer during the interview. In testing it anchored people before they had thought, which is leading in a behavioral-science tool. Decision questions end with "Not sure? Say 'help me choose'", and choices are written neutrally.
- Step 3 plays back what it heard, then gives where to start and why, and up to three skills by plain title (skill name in brackets), each showing how it leads to the next and what to type. One closing question, with an offer to start elsewhere.
- New "How every line should sound" section: what, why, and what to do next in every message; plain words; every suggestion has a because; a clear tip to answer by dictation.
- Evals 1 and 2 updated. Catalog snapshot regenerated.

## 0.6.0 - 2026-11-25
Asks one question at a time, as grill-me does, and waits for the answer before the next. Version 0.4.0 told the navigator to ask every open question in one round, so a session opened with five numbered questions, some of which depended on the answers to others. The rounds wording and the two-question template are gone. A reply now opens with the first question, not with a summary of the topic or a list of skills. Recommended answers are for decisions only: a question about the person's own situation is asked plainly, without a guessed answer. The rule to word each question so "yes" accepts the recommendation is gone. Edited with Claude.

## 0.5.0 - 2026-11-25
When no library skill fits a step, the navigator recommends a guide from `references/resources.md`, the checked list of outside guides and method references, instead of leaving the step without a pointer. Edited with Claude.

## 0.4.0 - 2026-11-25
Rewritten to follow Matt Pocock's grilling skill (https://github.com/mattpocock/skills, MIT license, copyright Matt Pocock) nearly word for word: the problem is mapped as a design tree and grilled in rounds of numbered questions, each with a recommended answer. The one addition is that recommendations name the library skills that do the work, and once the person confirms a shared understanding, the navigator recommends skills in the order to use them. The modes, output templates, voice block, specialist check, and wrap-up are gone. Evals cut to three. Addresses expert review #21 (Zezhen (Michael) Wu): the navigator now interviews like grill-me before it recommends, with no route mode to fall into. Addresses expert review #23 (James Walsh): a long paste no longer triggers suggestions; the navigator interviews first and builds its first round on the pasted context. Addresses expert review #30 (Kelly): the template that showed a raw `<small>` tag is gone, and answers are short numbered questions with one-line recommendations. Edited with Claude.

## 0.3.1 - 2026-11-24
Wording only: "What it draws on" no longer points to a decision record that has left the repository. Edited with Claude.

## 0.3.0 - 2026-11-13
Rebuilt around two modes. The navigator now opens with a choice: an interview that asks about the program one question at a time, adapted from Matt Pocock's grill-me skill, or suggestions straight away. An interview ends with a short brief ("What we settled", "Still open") and then the recommendation. Conversation is no longer a mode; a plain question is answered first, then the choice is offered. One recommendation template replaces the route and guide templates. Existing workflows are recommended from the catalog snapshot, which now lists them and records where each skill's evidence has been tested; a workflow file is drafted only on request. A recommendation is one workflow or up to three skills, in about 250 words. The skill text outside the templates is about a quarter shorter. Edited with Claude.

## 0.2.0 - 2026-11-11
Conversation is now the default mode: the navigator answers what was asked as a thought partner, says which parts come from the library and which are general knowledge, and offers a skill only when the person wants to do something. Route and guide replies are written as sentences rather than labeled fields, and end with next moves and their reasons instead of "Next action". Workflow runs say which step the person is on. Carries the shared voice block. Edited with Claude.

## 0.1.2 - 2026-11-10
Wording only: says where a skill's evidence has been tested in plain words, following the renamed `tested_in` field. Edited with Claude.

## 0.1.1 - 2026-10-13
Points the live-catalog fallback at the renamed repository, `agency-fund/besci-skills`. No change to behavior.

## 0.1.0 - 2026-10-08
First version. Route and guide modes, catalog snapshot in references, stage crosswalk, specialist check, workflow-draft output. Five evals. Not yet reviewed. An agency-centered variant is planned for a later version.
