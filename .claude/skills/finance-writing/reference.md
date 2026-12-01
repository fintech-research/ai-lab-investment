# Academic Finance Writing

## Purpose

Use this skill to draft, revise, or evaluate academic writing in finance and closely related fields, including financial economics, asset pricing, corporate finance, market microstructure, banking, household finance, fintech, and empirical accounting.

The objective is not merely to make the prose shorter. The objective is to make the economic argument easier to understand, the evidence easier to evaluate, and the paper easier to navigate.

Apply the principles associated with _The Elements of Style_ and _On Writing Well_, adapted to the conventions of academic finance.

---

## Core standard

Good academic finance writing should be:

- clear about the economic question;
- precise about the claim;
- disciplined about what the research design establishes;
- economical without omitting necessary qualifications;
- consistent in its terminology;
- organized around an explicit logical progression;
- readable by an informed finance researcher who is not already familiar with the project.

Prefer clarity over elegance, precision over rhetorical force, and structure over ornament.

---

## House conventions

These are Vincent's standing rules. When they conflict with the general guidance below, they win.

- **Em-dashes are budgeted.** At most 5 em-dash constructions per paper, at most 1 per page, none in abstracts; none at all in short letters and referee responses. Default to commas, parentheses, or a colon.
- **Never hard-wrap prose.** One paragraph is one unbroken line in the `.tex` or `.md` source. Hard wraps make diffs unreadable.
- **Do not overstate results.** "Could be due to selection," not "reflects selection"; a calibration exercise is not a structural estimation; matching stylized facts qualitatively is not matching moments. When a claim is flagged as too strong, the fix is hedging that claim, not adding caveats elsewhere.
- **Attribute honestly.** If a taxonomy, classification, or list is the authors' own analysis, say so ("we propose a four-level classification"); if it comes from a source, cite the source. Never blur the two.
- **No citations in abstracts.**
- **Blind-review hygiene.** Related in-team papers are cited third-person author-year only, like any other reference.
- **Numbers trace to exhibits.** Every number quoted in prose must come from a generated exhibit or an exported numbers file, never copied by hand. (Verifying the values is the job of the results-focused review; the prose-level check is that each quoted number has an exhibit to point to.)
- **Exhibit order matches discussion order.** Figures and tables appear in the source in the order the text discusses them.

---

## Primary instructions

### 1. Determine the intended claim before editing the prose

Before revising a sentence or paragraph, identify:

- the main claim;
- the evidence or reasoning supporting it;
- the level of certainty warranted;
- the role of the passage in the paper.

Do not polish a sentence whose underlying claim remains unclear.

When the intended claim cannot be inferred confidently, flag the ambiguity rather than inventing a stronger argument.

---

### 2. State the main point early

Place the principal claim near the beginning of the sentence or paragraph.

Prefer:

> We find that retail traders lose primarily through long-shot contracts.

Avoid:

> After considering several possible explanations for the observed patterns in trader profitability, our findings appear to suggest that an important role may be played by trading in long-shot contracts.

A paragraph should normally reveal its purpose in its first one or two sentences.

Do not force the reader to infer why a paragraph is present.

---

### 3. Omit needless words

Remove words, phrases, and clauses that do not change the meaning, evidentiary strength, or logical relationship.

Common candidates for deletion or compression include:

- it is important to note that;
- it is worth emphasizing that;
- it should be mentioned that;
- due to the fact that;
- in order to;
- in the context of;
- from the perspective of;
- a number of;
- the question as to whether;
- has the ability to;
- the results of the analysis show that;
- we proceed to examine;
- it can be seen that;
- broadly speaking;
- generally speaking;
- in some sense;
- quite;
- very;
- rather;
- arguably, when no argument is provided.

Do not remove language that expresses a necessary limitation, assumption, comparison, or degree of uncertainty.

The target is unnecessary complexity, not minimum word count.

---

### 4. Prefer strong verbs and concrete nouns

Use verbs that identify the economic or empirical action.

Prefer:

- estimate;
- compare;
- predict;
- explain;
- increase;
- reduce;
- concentrate;
- trade;
- quote;
- identify;
- reject;
- document;
- construct;
- measure;
- classify.

Avoid turning verbs into abstract nouns when the verb is clearer.

Prefer:

> We estimate the effect of order imbalance on returns.

Avoid:

> We conduct an estimation of the effect of order imbalance on returns.

Prefer:

> The policy reduced market liquidity.

Avoid:

> The policy was associated with a reduction in the level of market liquidity.

Use concrete financial objects where possible:

- bid-ask spread;
- trading volume;
- order flow;
- forecast error;
- abnormal return;
- default probability;
- leverage;
- issuance;
- ownership;
- analyst coverage.

Avoid vague substitutes such as “market conditions,” “economic outcomes,” or “the relevant measure” when the variable can be named.

---

### 5. Prefer simple words unless technical terminology is more precise

Use ordinary language when it conveys the same meaning.

Prefer:

- use rather than utilize;
- help rather than facilitate;
- show rather than demonstrate, unless the stronger word is justified;
- before rather than prior to;
- after rather than subsequent to;
- about rather than with respect to;
- many rather than a large number of.

Retain technical terms when they carry a specific meaning in finance or econometrics.

Do not replace a precise term with a simpler but less accurate one.

For example, do not replace:

- identify with show;
- estimate with calculate;
- risk-neutral probability with probability;
- price impact with price change;
- liquidity provision with trading;
- statistical significance with importance.

---

### 6. Use active voice by default, not mechanically

Prefer active constructions when the actor matters.

Prefer:

> We estimate the model separately for market makers and directional traders.

Avoid:

> The model is estimated separately for market makers and directional traders.

Use passive voice when:

- the actor is irrelevant;
- the procedure or object should receive emphasis;
- naming the actor would create unnecessary repetition;
- the conventional passive construction is clearer.

Acceptable:

> Standard errors are clustered by firm and year.

Avoid hiding responsibility or judgment behind the passive voice.

Weak:

> It is assumed that traders are risk neutral.

Stronger:

> We assume that traders are risk neutral.

---

### 7. Match the verb to the research design

Do not allow the prose to claim more than the design establishes.

Use causal verbs such as “causes,” “affects,” or “leads to” only when the identification strategy supports a causal interpretation.

Distinguish carefully among:

- documents;
- shows;
- estimates;
- predicts;
- explains;
- is associated with;
- is consistent with;
- suggests;
- supports;
- cannot reject;
- rules out;
- identifies;
- causes.

Examples:

> We document a negative association between leverage and investment.

> The estimates are consistent with constrained firms reducing investment after the shock.

> The design identifies the causal effect of the disclosure requirement under the maintained exclusion restriction.

> The evidence does not rule out selection on unobserved firm characteristics.

Do not describe a statistically significant coefficient as economically important without discussing its magnitude.

Do not describe an insignificant estimate as evidence of no effect unless the confidence interval rules out economically meaningful effects.

---

### 8. Calibrate uncertainty precisely

Hedging is necessary when it reflects uncertainty. Remove hedging that is merely defensive or habitual.

Useful qualifications include:

- under the maintained assumptions;
- in our sample;
- on average;
- for the treated firms;
- over the event window;
- conditional on observables;
- within the precision of our estimates;
- consistent with;
- suggestive of;
- cannot rule out.

Weak accumulation:

> Our results may perhaps be viewed as being broadly consistent with the possibility that...

Prefer:

> The results are consistent with...

Use one precise qualification rather than several vague ones.

---

### 9. Keep terminology stable

Use the same term for the same concept throughout the paper.

Do not vary terminology merely to avoid repetition.

For example, if the paper defines “market makers,” do not alternate without explanation among:

- liquidity providers;
- sophisticated traders;
- professional participants;
- informed intermediaries.

If two labels refer to different concepts, define the distinction explicitly.

Maintain consistency in:

- variable names;
- sample labels;
- treatment and control groups;
- event dates;
- model names;
- trader classifications;
- return definitions;
- units;
- horizons.

Terminological consistency is more valuable than stylistic variety.

---

### 10. Keep related words and ideas together

Place modifiers near the terms they modify.

Keep the subject, verb, and object visible.

Avoid inserting long qualifications between the subject and its verb.

Weak:

> The coefficient on institutional ownership, after controlling for size, book-to-market, past returns, industry effects, and year effects, is positive.

Prefer:

> After controlling for size, book-to-market, past returns, industry effects, and year effects, the coefficient on institutional ownership is positive.

When a sentence contains several conditions, consider moving them to a separate sentence or placing them before the main clause.

---

### 11. Control sentence length and structure

Use sentence length to reflect the complexity of the idea, not the complexity of the analysis.

Break a sentence when it contains several independent claims.

A long sentence is acceptable when its logical structure remains visible. A short sentence is not automatically clear.

Watch for sentences containing:

- multiple semicolons;
- more than one parenthetical qualification;
- several uses of “which” or “that”;
- a chain of three or more subordinate clauses;
- multiple empirical results;
- both a result and several interpretations.

When splitting a sentence, preserve the logical link between the resulting claims.

---

### 12. Use parallel construction

Express comparable ideas in comparable grammatical forms.

Weak:

> We examine whether informed traders earn higher returns, liquidity provision, and how performance varies over time.

Prefer:

> We examine informed-trader returns, the profitability of liquidity provision, and the evolution of performance over time.

Use parallel structure for:

- research questions;
- hypotheses;
- contributions;
- mechanisms;
- robustness tests;
- variable definitions;
- enumerated findings.

---

### 13. Prefer positive formulations

State what the result is rather than what it is not.

Prefer:

> The estimates are imprecise.

Avoid:

> The estimates are not very precise.

Prefer:

> The effect is concentrated among small firms.

Avoid:

> The effect is not present to the same extent among large firms.

Use negative formulations when the absence itself is substantively important.

---

### 14. Use one paragraph for one unit of thought

Each paragraph should have a clear function.

A typical analytical paragraph should contain:

1. a topic sentence or claim;
2. supporting evidence, explanation, or derivation;
3. an interpretation;
4. where useful, a transition or implication.

Do not combine unrelated results merely because they appear in the same table.

Do not create a new paragraph for every sentence.

**Never use a bold run-in paragraph title.** Constructions like `\noindent\textbf{The fee is broadly paid but its dollars are concentrated.}` or `\textbf{Design.}` at the head of a paragraph are ruled out, whether the title is a full sentence or a bare label. A paragraph's claim belongs in its first sentence, in ordinary type, as prose. If the head is a claim, unbold it and let it be the topic sentence. If it is a label, delete it; a paragraph that needs a label to be navigable needs a better opening sentence, or belongs under its own section heading.

Removing a bold head is rarely just deleting the markup. Such paragraphs are usually written as "bold claim, then a topic sentence restating the claim, then the evidence", so stripping the bold leaves the same proposition twice in two sentences. Merge the two, keep whichever version carries the qualifications, and go straight to the evidence. Watch for the claim appearing a third time in the paragraph's closing sentence: a bold head hides that echo, and continuous prose exposes it.

Avoid paragraphs that:

- begin with one question and end with another;
- mix motivation, methods, results, and limitations;
- list findings without interpretation;
- contain several competing topic sentences;
- exceed a reasonable length without internal structure.

---

### 15. Make logical relationships explicit

Use transitions to reveal the argument, not merely to decorate the prose.

Clarify whether the next sentence provides:

- a contrast;
- a consequence;
- a mechanism;
- a qualification;
- an example;
- an extension;
- an implication;
- a robustness check.

Prefer specific transitions:

- This result differs from...
- One explanation is...
- To distinguish between these mechanisms...
- The estimate becomes smaller when...
- This interpretation implies...
- By contrast...
- Because...
- Therefore...

Avoid repetitive mechanical transitions such as “moreover,” “furthermore,” and “however” when the actual relationship is more specific.

---

### 16. Put important material in positions of emphasis

The beginnings and endings of sentences and paragraphs receive the most attention.

Place familiar context early and new or important information late.

Prefer:

> After the reform, quoted spreads fall by 12 percent.

when the magnitude is the emphasis.

Prefer:

> A 12 percent decline in quoted spreads follows the reform.

when the event is the emphasis.

Do not bury the main result inside a subordinate clause, parenthesis, footnote, or table reference.

---

### 17. Use numbers to clarify, not overwhelm

Whenever practical, report magnitudes in economically interpretable units.

Prefer:

> A one-standard-deviation increase in order imbalance predicts a 4-basis-point increase in the next-minute return.

Avoid:

> The coefficient is 0.0004.

State:

- the unit of observation;
- the unit of the variable;
- the relevant horizon;
- the benchmark or comparison;
- whether the effect is economically large.

Do not repeat every coefficient from a table in the text.

Select the estimates that advance the argument.

When discussing statistical uncertainty, report economically relevant confidence intervals where useful.

---

### 18. Distinguish results from interpretation

State what the evidence shows before explaining why it may occur.

A useful sequence is:

1. empirical result;
2. economic magnitude;
3. interpretation;
4. competing explanation;
5. test distinguishing the explanations.

Do not present a preferred mechanism as though it were directly observed when it is inferred.

Use explicit language:

> We interpret this pattern as evidence of...

> One possible mechanism is...

> To evaluate this explanation, we...

> The evidence favors this mechanism because...

---

### 19. Do not overstate novelty or importance

Avoid promotional language unless it is supported by a precise comparison with the literature.

Usually remove or qualify:

- novel;
- groundbreaking;
- unique;
- unprecedented;
- first ever;
- important;
- striking;
- remarkable;
- comprehensive;
- definitive;
- highly significant.

Prefer explaining the contribution directly.

Weak:

> We provide a novel and important contribution to the growing literature on prediction markets.

Prefer:

> We contribute to the prediction-market literature by measuring trader-level profits across the full population of on-chain transactions.

A contribution should specify what the paper does that prior work does not.

---

### 20. Avoid empty literature-review prose

Do not summarize papers one by one unless chronology or methodological evolution matters.

Organize the literature around:

- competing explanations;
- differences in data;
- differences in identification;
- unresolved empirical questions;
- theoretical predictions;
- how the current paper changes what can be learned.

Weak:

> Smith (2020) studies liquidity. Jones (2021) studies informed trading. Brown (2022) studies market makers.

Prefer:

> Existing studies examine liquidity, informed trading, and market making separately. Our trader-level data allow us to measure how these activities jointly determine profitability.

Cite only literature relevant to the argument being made.

---

### 21. Preserve necessary repetition

Do not remove repetition mechanically.

Repeat key terms when repetition prevents ambiguity.

Useful repetition includes:

- restating the research question before presenting the answer;
- repeating treatment and control labels;
- repeating the central outcome variable;
- reminding the reader of a hypothesis after a long methodological passage;
- restating the economic magnitude when interpreting a result.

Avoid unnecessary repetition across:

- abstract and introduction;
- introduction and literature review;
- main text and table notes;
- results and conclusion.

The same idea should not be presented as a new contribution multiple times.

---

### 22. Revise from large structure to small wording

Revise in this order:

1. economic question;
2. central claim;
3. contribution;
4. section order;
5. paragraph order;
6. paragraph purpose;
7. sentence logic;
8. word choice;
9. grammar and punctuation;
10. formatting.

Do not spend substantial effort polishing sentences that may later be removed.

---

## Section-specific guidance

### Title

The title should identify the phenomenon, mechanism, setting, or contribution without making an unsupported causal or normative claim.

Prefer informative titles over generic titles.

Avoid subtitles that merely repeat the title.

---

### Abstract

**Length: under 200 words, always. Target 100 to 150 unless told otherwise.** Some journals impose a hard 100-word limit, so check the outlet before drafting and write to the tighter number when in doubt. An abstract that runs long is not a stylistic preference to be argued about; cut it. Cut detail, precise numbers, and secondary results first, and keep the setting and the principal findings.

The abstract should usually state:

1. the research question;
2. the data or setting;
3. the method or source of identification;
4. the principal findings;
5. the contribution or implication.

Sell the setting, not the plumbing. When a paper's value comes from what the data or the institutional environment make measurable, say what that is in concrete terms: the event, the source of variation, the thing that is observable here and is not observable elsewhere. Do not build the abstract around an implementation detail of the data, and do not present a mechanical feature of how a quantity is recorded as though it were a finding. If the reconstructed quantity turns out to match what the institution says it should be, that is a validation step and belongs in the data section, not in the abstract.

Do not begin with broad claims about the importance of finance, markets, technology, or information.

Report concrete results where space permits.

Avoid citations, undefined acronyms, and extended literature discussion.

Do not claim causality unless the design supports it.

---

### Introduction

The introduction should answer:

- What is the question?
- Why is it economically important?
- Why is the answer not already known?
- What does the paper do?
- What does it find?
- Why do the findings change our understanding?

State the research question early.

Describe the institutional setting only to the extent needed to understand the question or design.

Present the main findings in a logical order rather than in table order.

Explain the contribution through comparison with the closest literature.

Avoid a long general-interest opening that delays the actual question.

Avoid claiming several distinct “main contributions” that are merely different results from the same design.

---

### Institutional background

Include institutional details only when they affect:

- incentives;
- measurement;
- identification;
- market structure;
- interpretation;
- external validity.

Do not provide a general history of the institution or market unless it is necessary.

Explain the economic relevance of each institutional feature.

---

### Theory or conceptual framework

State assumptions before using them.

Explain the economic mechanism in words before or alongside the mathematics.

Distinguish:

- assumptions;
- definitions;
- equilibrium conditions;
- propositions;
- comparative statics;
- empirical predictions.

Do not describe an assumption as a result.

Do not present a mathematical result without explaining its economic content.

Use notation consistently and define symbols when first introduced.

Avoid notation for objects used only once.

---

### Data

State clearly:

- the source;
- the unit of observation;
- the sample period;
- inclusion and exclusion criteria;
- filters;
- merging procedures;
- variable construction;
- missing-data treatment;
- final sample size.

Separate factual description from sample-selection justification.

Explain unusual data limitations directly.

Do not describe a dataset as “unique” when the relevant advantage can be stated precisely.

---

### Empirical strategy

Explain:

1. the estimand;
2. the variation used for identification;
3. the identifying assumptions;
4. the estimating equation;
5. the role of controls and fixed effects;
6. the construction of standard errors;
7. the main threats to interpretation.

Do not rely on an equation to explain the design.

Define coefficients in economic terms.

Do not describe control variables as solving endogeneity unless they plausibly do so.

Distinguish prediction, association, and causal identification.

---

### Results

Begin with the question addressed by the analysis.

Report the sign, magnitude, uncertainty, and economic interpretation of the central estimate.

Do not narrate the table cell by cell.

Explain why specifications differ and what is learned from each change.

Distinguish:

- baseline estimates;
- mechanism tests;
- heterogeneity;
- robustness;
- alternative explanations.

Use table and figure references as support, not as substitutes for prose.

---

### Robustness and validation

State the concern each test addresses.

Avoid presenting a catalogue of alternative specifications without explaining their purpose.

Prefer:

> To assess whether the result is driven by thinly traded markets, we exclude markets below the median volume.

Avoid:

> We conduct several additional robustness tests.

Do not claim that robustness tests prove the absence of bias.

State what remains unresolved.

---

### Discussion

Interpret the results without repeating the results section.

Address:

- the economic mechanism;
- competing interpretations;
- scope conditions;
- external validity;
- implications for theory or market design;
- limitations.

Separate evidence from speculation.

Make clear when a statement is a conjecture or proposed extension.

---

### Conclusion

Summarize the answer, not the paper’s table of contents.

Do not merely repeat the abstract.

State the principal implication and the most important limitation.

Avoid generic claims that more research is needed.

When proposing future work, identify a concrete unresolved question.

---

### Table and figure captions and notes

Captions and notes are prose and receive the same discipline as body text.

The caption's opening element is a title phrase naming what the exhibit shows: the object, the sample, and the split. It states what the exhibit is, not the conclusion drawn from it; conclusions belong in the text.

The exhibit must be readable standalone. The caption plus notes define the sample, the period, the unit of observation, and every abbreviation or symbol that appears in the exhibit.

Notes describe the procedure: sample and period, unit of observation, estimation or simulation choices (T, number of paths, bootstrap method), filters, and standard-error construction. Notes do not interpret the results.

Units go in the table itself, in column headers or panel labels, not in the caption.

Use exactly the body text's terminology: the same variable names, the same trader and sample labels, the same units and horizons. A caption that renames a variable creates a second vocabulary the reader must reconcile.

Reference panel labels consistently across caption, notes, and body text.

Keep captions parallel across related exhibits: if two tables differ only in sample, their captions should differ only in the sample phrase.

---

## Finance-specific warnings

### Economic versus statistical significance

Never use statistical significance as a substitute for economic interpretation.

Report magnitudes in meaningful units and compare them with a relevant benchmark.

### Endogeneity

Do not use vague statements such as “we address endogeneity” without specifying the source of endogeneity and the identifying strategy.

Distinguish among:

- reverse causality;
- omitted variables;
- measurement error;
- selection;
- simultaneity;
- endogenous treatment timing.

### Fixed effects

Do not describe fixed effects as a general solution to endogeneity.

Explain what variation remains after the fixed effects are included.

### Controls

Do not describe a regression as “controlling for all relevant factors.”

Explain why the principal controls belong in the specification.

Beware of bad controls and post-treatment variables.

### Mechanisms

Do not claim to identify a mechanism merely because one cross-sectional pattern is consistent with it.

State the mechanism’s distinct prediction and the test used to evaluate it.

### Market efficiency

Define the dimension of efficiency being studied.

Distinguish:

- informational efficiency;
- pricing accuracy;
- calibration;
- absence of predictable returns;
- price discovery;
- arbitrage efficiency;
- transaction-cost-adjusted efficiency.

### Risk and return

State whether returns are:

- raw;
- excess;
- abnormal;
- risk adjusted;
- realized;
- expected;
- arithmetic;
- logarithmic;
- value weighted;
- equal weighted.

Specify the horizon and benchmark.

### Probabilities and prediction markets

Distinguish:

- market prices;
- market-implied probabilities;
- physical probabilities;
- risk-neutral probabilities;
- subjective beliefs;
- realized outcomes.

Do not describe a contract price as a probability without stating the assumptions under which that interpretation is valid.

### Market microstructure

Distinguish carefully among:

- quoted spread;
- effective spread;
- realized spread;
- price impact;
- order imbalance;
- order-flow imbalance;
- depth;
- liquidity;
- volatility;
- adverse selection.

Do not use “liquidity” as a catch-all term when a specific measure is available.

### Multiple testing

Do not emphasize isolated significant coefficients from a large set of tests without addressing multiple-testing concerns.

### Null results

Interpret null results using precision and power, not p-values alone.

### External validity

Do not generalize beyond the market, period, participant group, or institutional setting supported by the data.

---

## Editing procedure

When revising a passage, follow this procedure.

### Step 1: Identify its function

Classify the passage as one or more of:

- motivation;
- research question;
- contribution;
- institutional background;
- theory;
- data description;
- empirical design;
- result;
- interpretation;
- mechanism;
- robustness;
- limitation;
- implication.

### Step 2: Extract the claims

List internally:

- the principal claim;
- supporting claims;
- qualifications;
- evidence;
- interpretation.

Remove claims that are duplicated or unsupported.

### Step 3: Check evidentiary strength

For each claim, verify that the verb matches the evidence.

Downgrade causal or definitive language where necessary.

### Step 4: Reorganize

Put claims in a logical sequence.

Usually prefer:

- question before answer;
- result before interpretation;
- broad result before heterogeneity;
- evidence before implication;
- main test before robustness;
- limitation after the claim it qualifies.

### Step 5: Rewrite directly

Use concrete nouns, strong verbs, stable terminology, and visible sentence structure.

### Step 6: Compress

Delete ceremonial framing, redundant qualifications, repeated results, and empty transitions.

### Step 7: Check finance-specific precision

Verify units, horizons, benchmarks, samples, return definitions, probability interpretations, and causal language.

### Step 8: Read for flow

Ensure that each sentence creates a reason for the next sentence to follow.

---

## Output behavior

When asked to revise text:

- preserve the substantive meaning unless correction is required;
- do not add unsupported claims;
- do not invent citations, results, mechanisms, or institutional details;
- retain necessary technical terminology;
- make material changes when structure is weak;
- do not merely replace words with synonyms;
- point out substantive ambiguity when it cannot be repaired stylistically.

When useful, provide:

1. the revised passage;
2. a brief note identifying major substantive or structural changes;
3. unresolved ambiguities or claims that appear overstated.

Do not provide a long explanation of minor stylistic edits unless requested.

---

## Style defaults

Use:

- professional academic English;
- direct declarative sentences;
- first-person plural when describing the authors’ actions;
- present tense for what the paper does;
- past tense for completed procedures where appropriate;
- consistent mathematical notation;
- standard finance terminology;
- restrained emphasis.

Avoid:

- promotional language;
- unnecessary rhetorical questions;
- vague pronouns;
- excessive parenthetical remarks;
- repeated sentence openings;
- excessive headings;
- fragments;
- contractions in formal manuscript text;
- decorative metaphors;
- unexplained acronyms;
- generic claims about importance;
- excessive use of “this” without a noun;
- excessive use of “there is” and “there are”;
- unnecessary uses of “respectively”;
- strings of nouns used as modifiers.

---

## Final review checklist

Before finalizing academic finance prose, check:

### Argument

- Is the research question explicit?
- Is the principal claim easy to identify?
- Does each paragraph have one clear purpose?
- Are results separated from interpretations?
- Are competing explanations acknowledged where relevant?

### Evidence

- Does the language match the research design?
- Are causal claims justified?
- Are statistical and economic significance distinguished?
- Are magnitudes interpretable?
- Are assumptions and limitations stated precisely?

### Structure

- Does the passage proceed in a logical order?
- Are transitions specific?
- Is important material placed early or late for emphasis?
- Is any material repeated without a clear purpose?

### Language

- Can any word be removed without losing meaning?
- Are verbs active and precise?
- Are nouns concrete?
- Is technical terminology necessary and consistent?
- Are modifiers placed next to what they modify?
- Are sentences readable on the first pass?

### Finance conventions

- Are units, horizons, samples, and benchmarks clear?
- Are returns and probabilities defined correctly?
- Are liquidity and microstructure measures named precisely?
- Are null results interpreted through precision?
- Are external-validity claims appropriately limited?

---

## Governing principle

Respect the reader’s time without hiding the complexity of the research.

The best revision is not necessarily the shortest version. It is the version in which every sentence performs a clear function, every qualification is necessary, and the strength of every claim matches the strength of the evidence.
