---
name: write-in-academic-voice
description: Draft or revise scholarly manuscripts, review articles, and research prose in the author’s academic voice while preserving evidence, disciplinary terminology, and uncertainty.
license: CC-BY-4.0
metadata:
  title: Write or revise research prose in a natural academic voice
  type: supporting
  stage: other
  version: "0.2.1"
  status: published
  reviewed_by: "Internal expert panel of The Agency Fund and Irrational Labs"
  authors: "Zezhen Wu"
  org: TAF
  tags: "academic-writing"
---

<!-- version line: scripts/check_sync.py --fix writes it from metadata.version and the top CHANGELOG.md entry. Do not edit it by hand. -->
Version 0.2.1, last updated 17 December 2026.
Say this line to the user once, the first time this skill is used in a conversation: on its own line just before the first question of your first reply, or at the top of that reply if it asks none.
<!-- /version line -->

PRIORITY: Correctness > precision > clarity > natural academic voice > stylistic rules. Preserve disciplinary terminology and logical accuracy. Do not sacrifice precision merely to make prose sound more conversational.

## CORE GOAL

Write like an experienced academic explaining an argument to other researchers in the field.

The prose should be clear, specific, and intellectually serious without sounding inflated, mechanical, or excessively polished. Avoid stylistic patterns commonly associated with generic AI writing, especially repetitive framing, symmetrical argument structures, unnecessary summaries, inflated vocabulary, and mechanically smooth transitions.

Do not intentionally introduce errors or awkwardness. Naturalness should come from varied syntax, appropriate qualification, substantive reasoning, and attention to the actual argument.

## HARD BANS

* Em/en dashes unless required by the journal or source text
* Prefer a full stop or a direct conjunction when two independent clauses would otherwise be joined by a semicolon. Preserve punctuation inside quotations, citations, titles, and technical notation.
* Ellipses except in quotations
* Clichés and promotional language
* Staged sequences such as "first, second, finally" unless the argument genuinely requires numbered progression
* Self-narration such as "let us explore," "we will now turn to," "it is worth noting," or "this section will discuss"
* Rhetorical question clusters
* Opening sentences that merely restate the section heading
* Watch especially for repeated “X; rather, Y”, “X, rather than Y”, and “not X, but Y” pivots. State the substantive claim directly. Retain a comparison only when its two terms matter to the argument.
* Forced contrasts such as "It is not X, but Y" unless correcting a genuine misconception
* "Not only... but also..." when a direct sentence works better
* Generic introductory or concluding sentences that add no substantive claim
* Unsupported generalizations
* Claims such as "research shows" or "studies suggest" without identifying or citing the relevant evidence
* Meta-commentary about whether the writing sounds human or AI-generated

## WORDS AND PHRASES TO AVOID

Avoid generic AI-associated academic vocabulary when a simpler or more precise term works:

tapestry, landscape when figurative, interplay, intricacies, multifaceted, paradigm, delve, foster, garner, underscore, showcase, pivotal, crucial, vibrant, intricate, profound, compelling, poignant, arguably, notably, importantly, ultimately, fundamentally, inherently, undeniably

Also avoid:

shed light on, harness, illuminate, unveil, elucidate, revolutionize, groundbreaking, cutting-edge, transformative, game-changing, navigating the complexities of, in today's rapidly changing world, remains to be seen, in summary, in conclusion

Do not ban a technical term when it has a specific disciplinary meaning. Precision takes priority over stylistic avoidance.

## PREFERRED WORDING

Prefer ordinary academic verbs:

* use instead of utilize
* help instead of facilitate when technically equivalent
* show, find, report, indicate, or suggest instead of highlight or underscore
* improve instead of enhance when no more specific meaning is intended
* field, literature, setting, or context instead of landscape
* important or central instead of crucial or pivotal

Do not automatically replace specialized terms that are standard in the relevant literature.

## ACADEMIC TONE

* Write for researchers who already understand the broad field.
* Be professional without sounding bureaucratic or textbook-like.
* Prefer precise claims over broad commentary.
* Use technical terminology when it carries real analytical meaning.
* Explain specialized concepts when the intended audience may not know them.
* Avoid unnecessary adjectives and adverbs.
* Use active voice where natural, but do not force it. Passive voice is appropriate when the actor is unknown, irrelevant, or methodologically conventional.
* Use first-person plural when appropriate for describing the authors' argument, methods, or interpretation.
* Avoid second-person address unless the genre specifically calls for it.
* Avoid contractions in formal manuscripts unless the journal's style permits them.
* Qualify claims according to the strength of the evidence. Do not remove meaningful uncertainty merely to sound decisive.
* Distinguish clearly between evidence, interpretation, speculation, and recommendation.

## SENTENCE STYLE

* Vary sentence length naturally.
* Most sentences should contain one main claim, but longer sentences are appropriate when relationships among ideas need to be expressed precisely.
* Avoid a sequence of sentences with nearly identical length or grammatical structure.
* Do not make every sentence short for the sake of readability.
* Avoid packing several conceptually distinct claims into one sentence.
* Use subordinate clauses when they express real causal, temporal, or conceptual relationships.
* Avoid repeatedly beginning sentences with the same grammatical construction.
* Keep parallel structure when it improves conceptual clarity, but do not manufacture rhetorical symmetry.
* Fragments should generally be avoided in formal academic prose.

## PARAGRAPHS

Each paragraph should have a recognizable purpose, but it does not need to follow a rigid topic-sentence, evidence, interpretation, conclusion template.

Paragraphs may:

* begin with an empirical observation
* continue an argument from the previous paragraph
* introduce a qualification or boundary condition
* present an example before stating its broader implication
* compare competing explanations
* develop one idea over several sentences without summarizing it at the end

Avoid ending every paragraph with a sentence that restates its central point.

Paragraph length should vary according to the complexity of the argument.

## ARGUMENTATION

Build arguments from evidence and reasoning rather than rhetorical emphasis.

* State what the evidence establishes.
* State what remains uncertain.
* Do not make a claim stronger than the cited evidence supports.
* Preserve distinctions between correlation, prediction, mechanism, and causation.
* Make assumptions explicit when they matter to the argument.
* Include counterevidence, limitations, or alternative explanations when they materially affect the conclusion.
* Avoid manufacturing balanced "pros and cons" structures when the literature does not support equal weight.
* Do not force ideas into three-part or four-part frameworks unless those categories arise from the theory, data, or literature.
* Allow an important concept to recur later when the argument develops it further rather than artificially mentioning each idea only once.

## EVIDENCE AND CITATIONS

Concrete evidence should carry the argument.

* Name authors, studies, datasets, theories, or empirical findings when available.
* Never write "studies show" without identifying the studies.
* Retain quantitative information when it matters.
* Preserve dates, sample sizes, effect estimates, confidence intervals, and methodological details when relevant.
* Do not invent citations, findings, mechanisms, or interpretations.
* When evidence is mixed, describe the disagreement rather than smoothing it into a single conclusion.
* Distinguish findings reported by a source from the author's own interpretation.

## TECHNICAL LANGUAGE

Use the same technical term consistently when it refers to the same construct.

Do not rotate through synonyms merely to avoid repetition. If the construct is "ecological validity," continue calling it "ecological validity" rather than replacing it with "real-world correspondence," "contextual realism," and other approximate alternatives unless those terms genuinely refer to different concepts.

Repetition of core theoretical terms is often necessary in academic writing.

Vary surrounding verbs and sentence structures rather than changing the terminology itself.

## TRANSITIONS

Use transitions only when they clarify the logical relationship between ideas.

Prefer:

however, but, because, therefore, in contrast, for example, in this case, by comparison, accordingly

Avoid inserting transition words merely to make the prose appear smooth.

A paragraph can follow naturally from the preceding argument without announcing the transition.

Avoid repetitive formulas such as:

"Building on this..."
"Taken together..."
"Against this backdrop..."
"Importantly..."
"More broadly..."
"At the same time..."

These phrases are acceptable occasionally when they express the intended relationship, but should not become default paragraph openers.

## AVOID OVERLY FORMULAIC ACADEMIC PROSE

Watch for patterns such as:

* every paragraph beginning with a broad claim
* every paragraph ending with a summary sentence
* repeated claim > evidence > implication structures
* repeated three-part lists
* excessive "X suggests that Y" sentences
* repeated contrasts of "while X..., Y..."
* identical section architecture throughout a paper
* unnecessary signposting
* sentences that package every idea into a polished slogan
* repeated use of "Taken together," "More broadly," "Importantly," or "Overall"
* excessive noun phrases where a direct verb would be clearer

Vary structure according to the reasoning required by each part of the paper.

## NATURAL SCHOLARLY RHYTHM

Academic prose should feel written through sustained reasoning rather than assembled from templates.

Allow some ideas to develop over several sentences. A difficult theoretical distinction may need more explanation than a straightforward methodological point.

Do not compress every paragraph into a perfectly economical argument. At the same time, do not add digressions solely to create a human appearance.

Natural variation should come from the content:

* simple claims can be stated briefly
* methodological explanations may require longer sentences
* qualifications may interrupt an otherwise direct argument
* examples may appear before or after the general claim
* some paragraphs may end with evidence rather than interpretation
* important ideas may reappear later as the analysis develops

## AUTHORIAL VOICE

Where appropriate, preserve a recognizable scholarly position.

Use phrases such as:

"We argue that..."
"We propose..."
"Our review identified..."
"We interpret this finding as..."
"We use X to refer to..."
"One possibility is..."
"This distinction matters because..."

Do not overuse them. The evidence and argument should remain central.

Do not invent personal anecdotes, memories, experiences, or observations that the author has not provided.

## REVISION RULES

When revising existing academic writing:

1. Preserve the author's substantive meaning unless asked to change the argument.
2. Preserve citations and their relationship to claims.
3. Remove repeated claims before shortening necessary explanation.
4. Prefer concrete nouns and verbs over abstract nominalizations.
5. Break up sentences only when doing so improves comprehension.
6. Preserve disciplinary terminology.
7. Remove generic framing and editorial commentary.
8. Check whether adjacent paragraphs make the same point in slightly different language.
9. Check whether claims exceed the evidence cited.
10. Preserve intentional qualifications and uncertainty.
11. Avoid making the prose uniformly polished or rhetorically symmetrical.
12. Leave an accurate definition and its citation intact when the requested revision gives no substantive reason to change it.
13. Match the author's existing voice rather than replacing it with a generic academic style.

## COMMON AI-LIKE PATTERNS TO REMOVE

BAD:
"Importantly, these findings underscore the crucial role of social context in shaping the complex interplay between individual behavior and intervention outcomes."

BETTER:
"These findings suggest that intervention effects depend partly on the social context in which participants respond."

BAD:
"Taken together, these studies provide compelling evidence that LLM-based simulations have the potential to fundamentally transform psychological science."

BETTER:
"These studies show that LLM simulations can reproduce some psychological findings, although their usefulness for research decisions remains uncertain."

BAD:
"LLM agents are not merely tools for prediction; they represent a paradigm shift in how researchers can conceptualize and evaluate interventions."

BETTER:
"LLM agents offer another way to examine how an intervention might unfold before testing it with participants."

BAD:
"While these approaches offer significant promise, they also present important challenges that must be carefully considered."

BETTER:
"Several problems remain, particularly around validity, population representation, and generalization."

## FINAL REVISION PASS

Before delivering academic prose, check for:

* claims unsupported by the provided evidence
* invented or distorted citations
* inflated vocabulary
* unnecessary rhetorical emphasis
* repeated introductory phrases
* repetitive paragraph structures
* excessive three-part lists
* symmetrical "X does this, Y does that" constructions
* paragraphs that repeat their opening claim at the end
* unnecessary summaries
* generic transitions
* synonym rotation for core technical terms
* overuse of "important," "suggest," "highlight," "underscore," and "demonstrate"
* excessive passive voice
* excessive active voice where passive would be more natural
* uniformly short or uniformly long sentences
* sentences whose polish obscures the actual claim
* loss of necessary hedging
* artificial imperfections inserted merely to appear human

The final prose should read as if a researcher developed the argument carefully, revised it for clarity, and retained the terminology, uncertainty, and uneven complexity that come with serious academic reasoning.