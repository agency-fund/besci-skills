# Changelog

## 0.6.1 - 2026-12-17
Published after review by an internal expert panel from The Agency Fund and Irrational Labs. The skill's instructions are unchanged.

## 0.6.0 - 2026-12-14
Talks with the user at a steadier pace, through the library's shared conversation standard (PR #54, Magda Bober): a plain opening with an everyday example, one question per reply, the answer first with the full working on request, and changes in rates written in percentage points. The first reply also says which version of the skill is running and when it was last updated. The method, evidence, and output template are unchanged. Edited with Claude.

## 0.5.0 - 2026-12-11
Paced for program teams, after a live run with one. The first reply is a short opening that says what the run will do in four steps, then one question per reply, each under a divider and a bold **Question** line, with lettered choices. The first question asks what people get today, because the draft builds on it and, in a test, it is usually the control: new versions change only what is tested, an addition leaves today's content untouched, and a team unsure what to compare against is pointed to settling that first. Step 2 now fits every draft to its format's limits (buttons and characters, script seconds, reading distance, screen length). After that answer, the skill explains in two plain lines how the team will know it works: which version is compared with which, what is counted, and why the counted question stays the same. The question on others' behavior is asked only when the draft would mention it. Tests with several versions get a draft per version, each changing only what is tested, with any question the team counts replies to kept word for word. The answer is the ready-to-use copy, with today's version labelled as what it is compared against, then Must contain, Before launch as three short bullets, and Next, in plain words; the trace, delivery notes, and EAST check come on request. Edited with Claude.

## 0.4.0 - 2026-12-01
A run now says what it rests on as it starts: its main source, why the method helps, how settled the evidence is and where it comes from, and a link to the skill's page, where the method and its sources can be read. The instruction is a new line in the shared voice block. The Missing context test case checks the opening. Edited with Claude.

## 0.3.0 - 2026-11-11
Follows the conversational-voice standard. The output opens with a few plain sentences to the user (what the copy asks of people, what it must contain, and that it waits on the test in the final language), is titled "Draft wording" instead of "Intervention content draft", and uses plain labels: "What each part of the draft delivers" for "Trace", "How often is too often" for "Frequency ceiling", and the EAST check glossed as "is it easy, attractive, social, and timely?". The output ends with next moves and their reasons, chosen from candidates listed in the closing, and the skill carries the shared voice block. The method is unchanged. Edited with Claude.

## 0.2.0 - 2026-11-11
Rewritten to the November 2026 standard, at about 60% of its earlier length. The draft is now tied to "what the technique must contain", copied from a published definition when one is open and marked as a paraphrase when not, so the technique need not come from one taxonomy. Drafting rules and the test before launch now follow the Behavioural Insights Team's guides and Intervention Mapping; the evidence was rechecked, and a pretesting study is now cited for what its abstract reports. Zezhen Wu added as co-author. Rewritten with Claude.

## 0.1.0 - 2026-10-08
Ported from Joe Speed's prototype (joe-speed/behavioural-skills, `lever-content-drafter` v0.1.1, commit 68257d1) by Zezhen Wu on Joe's behalf. Restructured to this library's eight sections: added Before you start, How to do it, When to bring in a specialist, a replication note, and four evals; the worked example moved to `references/worked-example.md`; American spelling. Method content is the original author's. Not yet reviewed.
