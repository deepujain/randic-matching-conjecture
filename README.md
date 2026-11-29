# Randić Matching Conjecture

Randić and harmonic bounds for fractional matchings.

How small can a graph's degree-weighted edge scores be when its matching size is fixed? This project develops analytical lower bounds, identifies sharp scales using credited graph families, and derives consequences for adjacency rank. Its goal is a reproducible mathematical argument with explicit limits on validity, novelty and usefulness.

**[Paper PDF](output/pdf/manuscript.pdf)** · [Visual explanation](https://deepujain.github.io/randic-matching-conjecture/) · [Current claims](CLAIMS.md) · [Full critical review and comments](research/FULL-REVIEW.md) · [LaTeX source](manuscript.tex)

## Specialist review and submission preparation

The [review packet](submission/README.md) contains claim-specific questions, prior-art comparisons, an unsent request draft, and checked venue/disclosure requirements. The paper now puts the principal results and constructions in the main text, with complete technical arguments in appendices. Human authorship details, specialist assessment and final approval remain outstanding; no external contact or submission has occurred.

## Strongest current results

Let F be the maximum fractional matching mass, R the ordinary Randić index, H the harmonic index and r the real adjacency rank of a finite simple undirected graph. Every unordered edge is counted once.

The strongest reviewed Randić bound is

$$
R \ge \frac{3}{2^{1/3}}F^{2/3} - CF^{1/3}[\log(2+F)]^P,
$$

where C,P are fixed finite absolute constants, independent of the graph. The leading coefficient, approximately **2.38110**, is best possible. A known construction starts complete bipartite and adds a matching inside its larger part; the resulting graph can contain triangles. It also requires an error of at least order F^(1/3). **A bounded O(F^(1/3)) error is not established here.** The logarithmic factor is not proved necessary, and the constants are enormous and unoptimized. This is asymptotic proof progress, not a practical numerical estimate.

![Reviewed proof progress, from a square-root error to a fixed logarithmic correction.](data/research-progress.png)

For the harmonic index, the paper proves

$$
H\ge\sqrt{8F}-185/6,\qquad
H>\sqrt{8F}-31/8\quad\text{when }F\ge7{,}777{,}636.
$$

The universal asymptotic additive deficit is exactly **31/8**, attained in the limit by a connected full-rank family. The same asymptotic constant holds for 2√r−H. The bound with constant 31/8 at every smaller finite mass remains unproved here. The best constant valid at **all** finite masses lies between 31/8 and 185/6.

The shorter [constant-one proof](CONSTANT-ONE.md) supplies useful uniform bounds:

$$
R\ge F^{2/3},\qquad \nu(G)\le R^{3/2},\qquad r\le2R^{3/2}.
$$

Here ν is the maximum ordinary matching size. A single edge attains the uniform constants one and two. Families with r of order t³ and R of order t² show that the power 3/2 cannot be lowered. For large rank the sharp asymptotic multiplier in r/R^(3/2) is (2/3)^(3/2), approximately 0.54433; this differs from the uniform constant two.

## Problem and solution in plain words

Think of a graph as dots joined by links. R adds a score for each link, giving smaller scores to links between dots with many neighbors. A fractional matching places weight on links, with each dot allowed at most one unit in total. Adjacency rank measures how many independent rows there are in the graph's connection table.

The question is how much matching weight or rank a graph can have while keeping its edge score small. Some proposed answers bounded rank by a fixed multiple of R. An exact 147-dot example has rank 145 and R=36, so even rank≤4R fails. Credited families make rank/R grow without bound. The power bound above gives the correct growth scale instead.

The proof first splits the score between fractional matching weight and the unused part of each link. It keeps original degrees throughout. Later arguments reserve cross-edge score, account for exceptional vertices, and pay for each lost unit of matching weight once. A finite iteration improves the error while bounding every propagated constant and size threshold **before** choosing a finite number of rounds for the graph. Taking a limit in constants that depend on an error exponent would not justify this step.

The harmonic score uses the sum of endpoint degrees instead of their product. Its proof selects high-degree vertices, retains matching weight elsewhere, and charges disjoint groups of links. A finite stability argument gives the explicit eventual threshold. The proof covers every graph in its stated range; small-graph enumeration is a separate diagnostic.

## Review, novelty and unfinished questions

The [complete finite Randić proof](research/overnight-randic-slack-interface-exploration.md) has [two](research/overnight-randic-slack-interface-review.md) [source audits](research/overnight-randic-slack-interface-second-review.md), and its integrated manuscript has [two](research/overnight-manuscript-polylog-review.md) [application audits](research/overnight-manuscript-polylog-second-review.md). Those reports identify their exact source snapshots. The [global adversarial read](research/overnight-final-global-adversarial-review.md) covers the Randić chain; its harmonic and classical-source limits are explicit.

The subsequent [full critical review](research/FULL-REVIEW.md) covers every paragraph and display of the current baseline paper, all executable source files, and current explanatory documents. It collects comments before changes, records dispositions, and links post-edit verification. Historical reports remain dated records in the [archive](research/README.md). Agent checks are correlated scrutiny, not external human refereeing or proof-assistant certification.

**Historical novelty remains unconfirmed, and the draft is not certified submission-ready.** The [bounded primary-source comparison](research/overnight-polylog-priority-comparison.md) and [independent assessment](research/overnight-polylog-final-priority-assessment.md) found no duplicate among the inspected statements, but did not establish exhaustive coverage. Classical inequalities, the rank bridge and extremal constructions retain their credit. The suggested constant one after Conjecture 9 of the inspected [2024 source](https://arxiv.org/abs/2402.12884v2) follows mathematically; that implication does not establish first resolution.

**To be continued:** the bounded one-third correction, the all-mass harmonic constant and specialist proof/priority assessment. Scoped [cross-rectangle stability](research/overnight-randic-rectangle-stability.md) and [restricted-core results](research/overnight-randic-incomplete-core.md) do not classify every extremal graph or resolve those universal questions. The [overnight final report](research/OVERNIGHT-FINAL-REPORT.md) preserves the completed campaign and resource account.

## Agent-assisted approach and roles

One lead directed bounded research and integrated the accepted results. At most three delegates worked concurrently, with separate report ownership. The [overnight plan](research/OVERNIGHT-PLAN.md) and [round record](research/round-2.md) preserve actual assignments, rejected shortcuts and limits.

| Role | Responsibility | Evidence |
| --- | --- | --- |
| Research lead and integrator | Select targets, compose analytical arguments, resolve criticism, maintain manuscript and certificates, publish verified changes | [Main proof](CONSTANT-ONE.md), [final report](research/OVERNIGHT-FINAL-REPORT.md) |
| Mathematical reviewer | Challenge definitions, inequalities, edge cases, payment accounting and finite iteration | [Core](research/full-review-randic-core.md), [quantitative](research/full-review-quantitative.md) and [harmonic](research/full-review-harmonic-framing.md) reviews |
| Literature and extremal researcher | Check exact cited statements, inherited constructions and priority limits; explore bounded alternatives | [Prior-art report](research/literature-independent.md), [priority assessment](research/overnight-polylog-final-priority-assessment.md) |
| Certificate and code reviewer | Check explicit graphs with exact arithmetic and separate rank algorithms; challenge implementation and visualization | [Original exploration](research/exploration-independent.md), [code/document review](research/full-review-code-docs.md) |

Roles were reused as questions changed. Delegates inherited the session model without overrides; exact provider/model identifiers were unavailable in the records, so no specific model version is claimed. The sequence was source inspection, structural exploration, proof, adversarial review, exact witness checks, integration and publication. Agent agreement and numerical search failure were never treated as universal proof.

## Exact counterexamples

The source snapshot contains six syntactic rows for **three distinct inequalities**:

| Inequality | Registry rows | Exact witness |
| --- | --- | --- |
| r ≤ 3R | #1128, #6055 | 72-vertex clique-corona: 72 > 70.5 |
| r ≤ (2+√2)R | #6072 | [288-vertex clique-corona](PROOF.md), also refuted by the windmill below |
| r ≤ 4R | #881, #1140, #7778 | 147-vertex windmill: 145 > 144 |

A nonsingular 176-vertex witness has r=176, R=22216/507 and r−4R=368/507>0. No global minimum-order claim is made. The registry is a preserved historical snapshot, not a live assertion of unresolved status. See [source provenance](data/provenance.json), [saved rows](data/source-rows.json) and [families](STRONGER-RESULT.md).

![Graph counterexample and research summary.](data/visual-checkpoint.png)

## Reproduce and inspect

From the repository root, Python 3 with the standard library runs the exact checks:

```sh
python3 verify.py
python3 verify_extensions.py
python3 verify_constant_one.py --max-n 6
python3 verify_harmonic_witness.py
python3 research/exploration-check.py
python3 research/check_harmonic_finite_envelope.py
python3 -m unittest -v test_verifiers.py
```

The fixed-witness programs check explicit edge lists, connectivity, degree-weight sums and integer inverse or determinant certificates, plus separate finite-field elimination. The constant-one diagnostic checks all 33,868 labeled graphs through order six using rational rank, exact double-cover matching and rational lower intervals for radicals. Finite checks do not prove universal theorems. Assertion-based programs reject optimized Python so disabled assertions cannot produce a success report.

The first two commands regenerate deterministic witnesses/receipts. The fractional and harmonic diagnostics also record current script hashes and timings; to preserve their historical receipts, pass `--output /path/to/new-receipt.json`. Defaults are anchored to the script directory, while an explicit relative output remains relative to the caller. The [full-review verification snapshot](data/review-verification.json) records the reviewed revision's hashes, commands, results and measured verification times, before the repository naming and link updates. Earlier receipts keep their own provenance.

Browser checks require Playwright and Chrome: `node test_ui.cjs` (or set `PLAYWRIGHT_MODULE` to the installed module path). They compare every drawn edge against saved certificates and check exact displays, switching, accessible descriptions and all mobile selections. The visualization itself has no external dependencies. The native LaTeX editor compiles/previews the standalone source; with Tectonic installed, export using `tectonic --outdir output/pdf manuscript.tex`. The delivered PDF is rendered and visually inspected.

The original structural screen inspected selected statements from a 305,755-row source CSV. It was not an exhaustive problem survey. No paid compute, new keys, external contacts, paper submissions or profile changes were used.
