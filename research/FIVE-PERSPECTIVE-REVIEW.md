# Five specialist model perspectives: review, counterargument and revision

Review baseline: `d09b89a5c8261e64b084eaddbf2788286efeb07f`, manuscript SHA-256 `d66c92f6cec926c8e2506db6a557840f34d52b0c8320bc6ea8dfc4a77febd1d7`. Conducted 28 November 2026, America/Los_Angeles.

Five separately assigned model reviewers read the entire 2,026-line baseline manuscript before integration. Deep reconstruction was divided by specialty; complete reading does not mean every reviewer independently proved every inequality. Initial reports were collected before the rewrite, followed by cross-examination and focused checks of the revised passages. At most three reviewers were active concurrently, plus the integrator.

These are expert-style perspectives from the available model, not five human experts or five distinct model families. Their checks are correlated and do not certify historical novelty, formal correctness or publication readiness.

## Findings and overall disposition

No sustained mathematical defect was found in the arguments reconstructed within these reviews. The uniform theorem, quantitative iteration and harmonic endpoint survived the concrete challenges below. This is evidence within stated coverage, not a guarantee that no error exists.

The strongest justified revision was to improve precision and make the difficult steps easier to audit. The rewrite retains the numerical theorem statements, original displayed proof equations and three figures. It adds explicit definitions and derivations, reorganizes explanatory prose, and refreshes the public claims and specialist packet. No numerical search result was promoted into a universal proof.

## Five initial passes

| Perspective | Read coverage and deep focus | Initial report |
| --- | --- | --- |
| 1. Extremal graph theory and matching | Full manuscript; rederived short theorem, rank bridge, block inverse, matching certificates and sharpness asymptotics | [Extremal review](five-perspective/01-extremal.md) |
| 2. Quantitative extremal combinatorics | Full manuscript; reconstructed paid debts, all-hub count, mass-loss schedules, coefficient/threshold bounds and finite round selection | [Quantitative review](five-perspective/02-quantitative.md) |
| 3. Harmonic and weighted graph inequalities | Full manuscript; rederived universal bound, greedy selection, defect elimination, strict rational margins and endpoint construction | [Harmonic review](five-perspective/03-harmonic.md) |
| 4. Literature and research integrity | Full manuscript, README, claims and packet; checked attribution and parameter boundaries against saved source inspections, with no fresh exhaustive search | [Source-scope review](five-perspective/04-sources.md) |
| 5. Journal exposition and reproducibility | Every baseline sentence, display and caption; all current explanatory documents and packet files; checked definitions, navigation, notation and provenance | [Editorial review](five-perspective/05-editor.md) |

Each report distinguishes full reading from selective proof depth. The first review's new 33,861-graph check counts nonempty labeled graphs on orders two through six and used floating-point index comparisons; it is a diagnostic, not an independent exact certificate or a proof. Its exact rational polynomial expansion is separate. The earlier repository total of 33,868 also counts edgeless graphs and orders zero and one.

## Actual challenges and rebuttals

| Challenge | Counterargument checked | Resolution |
| --- | --- | --- |
| Substituting T=m may be outside the scalar function's decreasing interval | The preceding case split gives m≤2F², exactly the condition placing the stationary point at or beyond m | Objection dismissed after direct differentiation; regime remains explicit |
| The all-hub argument could ignore unloaded rows or spend the same surplus twice | Weighted column loads enter a PSD trace identity; the reserved remainder contains full rows. Alternative upper bounds use the same actual slack without restoring credit | No double payment demonstrated; add dependency and invariant explanations |
| A graph-dependent iteration might hide constants growing with the round count | Explicit coefficient envelopes and the finite gate table precede selection of k(F) | Argument survives; define thresholds by the maximum of all gate thresholds, not arbitrary sufficient values |
| A witness sequence alone does not prove a uniform extremal limit | The eventual theorem supplies the upper bound for every sufficiently large graph; the connected full-rank sequence supplies the lower bound on every tail | Define both tail suprema and explain the two directions |
| Minimizing both harmonic defects might use derivative bounds outside their valid path | First vary a at fixed actual P,E, then vary E only at a=0 | Sequence is valid; display both derivatives and state the order |
| A sign-sensitive denominator replacement could reverse the final gap | The numerator is proved positive before P≥b² is used | Existing ordering retained; no changed numerical constant |
| Removing repeated priority caveats could obscure inherited work | A precise local construction citation and one clear scope statement communicate attribution better than repeated generic disclaimers | Shorten captions while retaining local lineage, source versions and unresolved novelty |
| Global notation renaming could make the appendix easier to read | A sweeping symbol substitution would produce a large mathematical diff; local dictionaries identify the actual scoped quantities | Prefer explicit local resets and indexed coefficient mapping |

The full exchanges are in [extremal cross-examination](five-perspective/06-cross-extremal.md), [quantitative cross-examination](five-perspective/07-cross-quantitative.md), [editorial cross-examination](five-perspective/08-cross-editor.md), and [source cross-examination](five-perspective/09-cross-sources.md). Objections were resolved by displayed arguments rather than majority agreement.

## Consolidated changes

| Finding | Decision and implemented change |
| --- | --- |
| R1-D / R3-E4 / R5-E1 | Defined D_F(M) and D_r(M) as suprema over large-parameter graph classes; stated their limits and explained eventual upper bound plus witness lower bound |
| R1-D | Explicitly separated the uniform constants attained by a single edge from the larger asymptotic coefficient |
| R2-P3 | Fixed S0 before the master Q; defined each successor threshold as max(1, inherited threshold, every positive-power gate threshold) |
| R3-E1 | Displayed the external cross-edge charge before compressing it into the harmonic kernel |
| R3-E2 | Displayed the exact reciprocal tangent bounds behind the narrow b=35 polynomial margin |
| R3-E3 | Displayed Q_a and Q_E, with m=P+E fixed on the first path and the two minimizations explicitly sequential |
| R3-E5 | Restated H_X,H_Y and local P,E in the eventual proof; removed unused v=w/b |
| R4-S4-01 | Named two concrete unread harmonic theorem bodies and linked the broader framework/survey inspection limits in the specialist packet |
| R4-S4-02 | Identified the independent-hub matching-core join and distinguished the clique-hub/private-leaf modification locally, without an unchecked theorem number |
| R5-E2 / E3 | Added a five-stage appendix dependency map, invariant, stage interfaces and indexed multiplier dictionary; retained verified symbols instead of globally renaming them |
| R5-E4 / E5 | Clarified the sharpness section title, used the principal main-text theorem in its consequence, and shortened construction captions |
| R5-E6 / E7 | Updated current artifact navigation and review status, kept historical receipts separate, and retained factual assistance/human-approval disclosure |
| Integration follow-up | Replaced the ambiguous “reciprocal denominator” with the exact unsquared quantity after displaying Q_a |

The code algorithms were not rewritten: this review identified no demonstrated implementation defect, and the changes concern proof exposition and current documents. The interactive site's review label and navigation were updated; witness drawing and arithmetic behavior are preserved.

## Post-edit checks

The [quantitative integration audit](five-perspective/10-postedit-quantitative.md) and [harmonic integration audit](five-perspective/11-postedit-harmonic.md) checked the new mathematical passages against their actual source snapshot. Both found the additions correct and requested the same small denominator-wording clarification, which was implemented. Final editorial/source readbacks are retained with the other reports.

The [current verification manifest](../data/five-review-verification.json) records the final source/PDF and report hashes, baseline, preserved mathematical content, figure pages, compilation, rendering and executed checks. It does not claim that code tests or compilation establish the universal theorems. The enclosing Git commit identifies the published revision without placing a self-referential commit hash inside its own manifest.

Public report copies omit local filesystem paths and workflow administration; mathematical findings, objections, coverage and limitations remain. Older exact-source reviews and receipts remain unchanged in the archive.

## What remains unresolved

Historical priority still requires specialist assessment and fuller primary-source/citation coverage. The bounded O(F^(1/3)) Randić remainder and all-mass harmonic 31/8 inequality are not established here. Model agreement supplies neither external human review nor human authorship approval. No external contacts or paper submissions were made by this review task.
