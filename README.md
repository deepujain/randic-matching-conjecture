# Randić Matching Conjecture

How small can a graph's degree-weighted edge scores be when its maximum fractional matching size is fixed? This project develops universal inequalities for the Randić and harmonic indices, determines sharp asymptotic constants, and derives matching and adjacency-rank consequences.

**[Condensed paper (7 pages)](output/pdf/manuscript-condensed.pdf)** · **[Extended paper with complete proofs (30 pages)](output/pdf/manuscript.pdf)** · [Visual explanation](https://deepujain.github.io/randic-matching-conjecture/) · [Exact claims](CLAIMS.md) · [Five-perspective review and counterarguments](research/FIVE-PERSPECTIVE-REVIEW.md) · [Specialist packet](submission/README.md) · [LaTeX source](manuscript.tex)

## Two paper versions

The **condensed draft** contains the full uniform-bound proof, the principal quantitative statements, all three figures, and the sharpness constructions. It points to the extended companion for the long quantitative proofs; read the pair together for assessment. It is a venue-neutral submission candidate, not an approved standalone full-proof submission.

The **extended version** contains the same principal results plus the complete technical appendices, verification discussion, and disclosure. Neither version has been submitted. Human author details, specialist assessment, venue formatting, and final approval remain outstanding.

Sources: [condensed](manuscript-condensed.tex) and [extended](manuscript.tex). Build them with `tectonic --outdir output/pdf manuscript-condensed.tex` and `tectonic --outdir output/pdf manuscript.tex`. The [two-version verification receipt](data/two-paper-versions.json) records their source/PDF hashes and scope checks.

## Principal results

Graphs are finite, simple and undirected. F denotes maximum fractional matching mass, R the ordinary Randić index, H the harmonic index, ν the ordinary maximum matching size, and r real adjacency rank. Each unordered edge is counted once, with original graph degrees.

The strongest Randić statement is

$$
R \ge \frac{3}{2^{1/3}}F^{2/3} - CF^{1/3}[\log(2+F)]^P,
$$

for fixed finite absolute C,P>0. The leading coefficient **3/2^(1/3) ≈ 2.38110 is best possible**. Credited matched-join families also require an error of at least order F^(1/3). A bounded O(F^(1/3)) remainder is not established here, nor is a logarithmic loss proved necessary. The constants are enormous and unoptimized; the theorem is asymptotic rather than a practical small-graph estimate.

![Progression of the proved Randić remainder estimates.](data/research-progress.png)

The harmonic bounds are

$$
H\ge\sqrt{8F}-185/6,\qquad H>\sqrt{8F}-31/8\quad\text{for }F\ge7{,}777{,}636.
$$

The exact asymptotic deficit is **31/8**. Precisely, take the supremum of sqrt(8F)−H over all graphs with F≥M, then let M grow: its limit is 31/8. The analogous limit of the supremum of 2√r−H over r≥M is also 31/8. The eventual bound controls every sufficiently large graph; a connected full-rank sequence approaches the boundary. The best additive constant valid at every finite mass remains between 31/8 and 185/6.

A shorter [complementary-weight argument](CONSTANT-ONE.md) proves

$$
R\ge F^{2/3},\qquad \nu\le R^{3/2},\qquad r\le2R^{3/2}.
$$

A single edge attains the uniform constants one and two. These differ from the sharp large-parameter coefficients: for large rank, the optimal multiplier in r/R^(3/2) is (2/3)^(3/2) ≈ 0.54433. Families with r of order t³ and R of order t² force exponent 3/2.

## The problem and method in plain words

Think of dots joined by links. The Randić score assigns less weight to a link when its endpoints have many neighbors. A fractional matching distributes weight among links, with each dot allowed at most one unit in total. Adjacency rank measures the number of independent rows in the graph's connection table.

We ask how much matching or rank can coexist with a small edge score. A fixed linear rank bound fails: one explicit graph has 147 vertices, rank 145 and R=36, so rank≤4R is false. Known families make rank/R unbounded. The correct universal power is 3/2.

The short proof separates each edge's fractional matching weight from its unused weight and applies weighted Cauchy to both pieces. The stronger bound partitions vertices by degree, reserves enough edge score to pay for changes, and tracks all lost matching mass. A finite iteration bounds every inherited coefficient and threshold before its round count is chosen. The paper now gives a dependency map and local notation for that argument.

The harmonic proof selects high-degree vertices and charges disjoint edge contributions. Its delicate endpoint estimates are written out explicitly, including the derivative order and exact rational margins behind the threshold. The three manuscript figures explain the proof map, the rank-sharpness construction, and the harmonic-deficit family.

## Review and publication status

The [five-perspective ledger](research/FIVE-PERSPECTIVE-REVIEW.md) collects five specialist model readings, concrete objections, strongest counterarguments, dispositions, and the resulting rewrite. Each reviewer read the full baseline, while deep rederivation focused on a distinct specialty. No sustained mathematical defect was found within those checks. The accepted changes improve statement precision, proof navigation, local notation, threshold choice, harmonic algebra and attribution. Model reviews are correlated scrutiny; they are neither external human refereeing nor proof-assistant certification.

**Historical novelty remains unconfirmed.** The inspected [2024 matching paper](https://arxiv.org/abs/2402.12884v2) asks for an unrestricted positive coefficient and discusses coefficient one. The short theorem implies that suggested value for the stronger fractional parameter. This is a mathematical comparison with that version, not a first-resolution claim. Classical inequalities, the rank bridge and graph constructions retain their citations.

The [specialist packet](submission/README.md) contains exact review questions, a [prior-art comparison with concrete unread sources](submission/PRIOR-ART-COMPARISON.md), [venue/disclosure requirements](submission/VENUE-AND-DISCLOSURE.md), and an unsent request draft. Human author details, full-content human verification and final approval remain outstanding. No researcher has been contacted and no paper submitted.

The bounded one-third remainder and all-mass harmonic constant remain unfinished. [Scoped stability](research/overnight-randic-rectangle-stability.md) and [restricted-core results](research/overnight-randic-incomplete-core.md) do not classify all near-extremal graphs. Earlier campaigns, failed approaches and snapshot-specific audits remain in the [research archive](research/README.md), including the [earlier full review](research/FULL-REVIEW.md) and [overnight final report](research/OVERNIGHT-FINAL-REPORT.md).

## Agent-assisted research process

One lead integrated evidence and changes. During the research campaign, at most three delegates worked concurrently; the later five-perspective review used two waves and separate report ownership.

| Perspective | Responsibility |
| --- | --- |
| Extremal graphs and matching | Reconstruct the uniform theorem, rank bridge and sharpness families |
| Quantitative asymptotics | Challenge payments, mass loss, inherited gates and finite iteration |
| Harmonic inequalities | Recompute external charges, scalar bounds, thresholds and limiting deficits |
| Literature and research integrity | Separate inherited ingredients, candidate results and unresolved source comparisons |
| Journal exposition and reproducibility | Read every sentence, clarify interfaces and notation, check consistency and artifact provenance |

Reviewers inherited the available session model without overrides; distinct roles do not imply different model families or human credentials. The records distinguish complete reading from deep proof reconstruction. Numerical examples support diagnostics and never replace analytical proof.

## Exact counterexamples

The saved registry has six syntactic rows representing three distinct inequalities:

| Inequality | Snapshot rows | Witness |
| --- | --- | --- |
| r≤3R | #1128, #6055 | 72-vertex clique-corona: 72>70.5 |
| r≤(2+√2)R | #6072 | [288-vertex clique-corona](PROOF.md), also refuted by the windmill |
| r≤4R | #881, #1140, #7778 | 147-vertex windmill: 145>144 |

The nonsingular 176-vertex witness has r=176, R=22216/507 and excess r−4R=368/507. These are deductions from credited constructions; no minimum-order or current-open-status claim is made. See the [source provenance](data/provenance.json), [saved rows](data/source-rows.json) and [families](STRONGER-RESULT.md).

## Reproduction

From the repository root, Python 3 and its standard library run the exact mathematical diagnostics:

```sh
python3 verify.py
python3 verify_extensions.py
python3 verify_constant_one.py --max-n 6
python3 verify_harmonic_witness.py
python3 research/exploration-check.py
python3 research/check_harmonic_finite_envelope.py
python3 -m unittest -v test_verifiers.py
```

Fixed-witness checks use integer/rational certificates and separate finite-field elimination. The constant-one diagnostic covers all 33,868 labeled graphs through order six with rational rank, exact double-cover matching and rational radical intervals. These finite checks do not prove the universal theorems. Assertion-based programs reject optimized Python.

Commands can regenerate receipts. For the fractional and harmonic diagnostics, use a fresh `--output` destination to preserve historical results. Default paths are script-relative; explicit relative output paths are caller-relative. The [current revision manifest](data/five-review-verification.json) records the final source/PDF hashes, review coverage and executed validation. [Earlier review](data/review-verification.json) and [submission-preparation](data/submission-preparation-verification.json) manifests validate their own snapshots.

The editor compiles the standalone LaTeX source. With Tectonic installed, export using `tectonic --outdir output/pdf manuscript.tex`. The interactive visualization has no external dependencies. Browser verification uses Playwright and Chrome via `node test_ui.cjs` (or `PLAYWRIGHT_MODULE` for its installed path), checking complete edge lists, exact displays and mobile selections.

The original screen examined selected conjectures from a 305,755-row CSV, not an exhaustive problem survey. Research used local resources without paid compute or new keys. Subsequent public repository and profile updates were explicitly authorized.
