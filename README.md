# Randić and harmonic bounds for fractional matchings

Every finite simple graph satisfies

\[
R\ge\nu_f(G)^{2/3},\qquad \nu(G)\le R^{3/2},\qquad \operatorname{rank}(A)\le2R^{3/2}.
\]

Here R is the ordinary Randić index, A the ordinary adjacency matrix, and ν the maximum matching size. Explicit connected graphs with nonsingular adjacency and perfect matchings show that the power **3/2 cannot be lowered**. Here ν_f is the fractional matching number. The uniform constants one and two are sharp for all graphs, attained by a single edge. The sharp asymptotic multipliers are now proved below, separately from these all-graph constants.

**[Visual explanation](https://deepujain.github.io/graph-conjecture-lab/)** · [Constant-one proof](CONSTANT-ONE.md) · [Extremal families](STRONGER-RESULT.md) · [Paper PDF](output/pdf/manuscript.pdf) · [Manuscript source](manuscript.tex)

The strongest reviewed result now has a **fixed logarithmic correction**:

\[
R \ge \frac{3}{2^{1/3}}\nu_f^{2/3} - C\nu_f^{1/3}[\log(2+\nu_f)]^P,
\]

![Reviewed proof progress, from a square-root error to a fixed logarithmic correction.](data/research-progress.png)

where C and P are finite absolute constants, independent of the graph. The leading coefficient, approximately **2.38110**, is best possible, attained asymptotically by a known complete bipartite graph with a matching added inside its larger part. That family requires an error of at least order ν_f^(1/3). **A bounded multiplier at that scale remains unproved here:** this proof still has a growing logarithmic factor. In particular it proves an error O_ε(ν_f^(1/3+ε)) for every fixed ε > 0.

The [complete finite proof](research/overnight-randic-slack-interface-exploration.md) has [two](research/overnight-randic-slack-interface-review.md) [independent source audits](research/overnight-randic-slack-interface-second-review.md). Each round reduces the excess exponent by one quarter. A strict margin absorbs inherited coefficients through explicit size thresholds; smaller preliminary cutoff steps keep their total matching loss bounded. The proof controls every constant and threshold uniformly before choosing the finite number of rounds for a graph. This step is essential: taking a limit in the earlier ε-dependent constants would not establish the result.

The **twenty-five-page paper** contains the full proof and all required intermediate results, including a self-contained weighted-row lemma. Its integration has [two](research/overnight-manuscript-polylog-review.md) [audits](research/overnight-manuscript-polylog-second-review.md). The [actual-neighbor payment](research/overnight-randic-reciprocal-moments.md) uses the exact matching gap and a stated fraction of unused edge weight; the [all-hub estimate](research/overnight-randic-next-hub-scale.md) reserves original cross index outside selected loaded rows. Each payment is used once. C and P are enormous and not optimized, so no practical numerical estimate is claimed.

**Historical novelty remains unconfirmed.** The [new targeted comparison](research/overnight-polylog-priority-comparison.md) records four new queries, two primary-statement comparisons and remaining coverage gaps. No duplicate was exposed in that bounded check; this does not establish priority. The [skeptical assessment](research/overnight-final-significance-assessment.md) explains why the analytical results merit specialist assessment while separating inherited constructions, unresolved priority and submission readiness. See [checkpoint 23](research/OVERNIGHT-CHECKPOINT-23.md) for acceptance, exact hashes and remaining limits; [checkpoint 22](research/OVERNIGHT-CHECKPOINT-22.md) records the preceding fixed-ε paper.

For the harmonic index H, the paper proves **H ≥ √(8ν_f) − 185/6** for every graph and the sharp eventual bound **H > √(8ν_f) − 31/8 whenever ν_f ≥ 7,777,636**. The universal asymptotic additive error is exactly **31/8**; a connected full-rank family approaches it. The same asymptotic constant holds for 2√rank(A)−H. The finite error 31/8 at every smaller matching mass remains unresolved. Read the [harmonic proof](HARMONIC-BOUND.md) and [finite-threshold audit](research/overnight-harmonic-stopping-schedule-review.md).

Reviewed supplements establish [cross-rectangle stability](research/overnight-randic-rectangle-stability.md) and its [side sizes](research/overnight-randic-rectangle-side-sizes.md), and a stronger one-third remainder for specified [nonregular core classes](research/overnight-randic-incomplete-core.md). These do not classify every extremal graph or prove a universal one-third remainder. The [matrix priority comparison](research/overnight-rectangle-priority.md) records classical projection and rounding precedents. The [protected-twin deletion theorem](research/overnight-harmonic-low-deficit-twins.md) gives safe harmonic reductions through degree four; the [degree-five refinement](research/overnight-harmonic-degree-five-boundary.md) leaves the global low-deficit case open. Earlier proof routes, failed steps and their audits remain in the [research record](research/OVERNIGHT-PLAN.md).

![Graph counterexample and research summary.](data/visual-checkpoint.png)

## What the proof does

Split the Randić edge sum into an optimal fractional matching and its complementary weights. Separate Cauchy bounds and a constrained minimization give a scalar inequality; an exact sum-of-squares identity proves the large-matching case, while the classical vertex-count bound handles small matchings. The known rank-to-fractional-matching bridge gives the rank result. A family with rank of order t³ and R of order t² proves optimality of the exponent. Earlier [mixed-edge](FRACTIONAL-BOUND.md) and [degree-threshold](UPPER-BOUND.md) proofs are retained as weaker historical routes.

## Problem and solution in plain words

Think of a graph as dots joined by links. The Randić index R adds a score for each link, giving smaller scores to links between dots that have many neighbors. Adjacency rank measures how many linearly independent rows there are in the graph's connection table. The question is how large that rank can be when R is fixed.

Some proposed answers said rank is at most a fixed multiple of R. An exact 147-dot example has rank 145 and R=36, so even the proposed bound rank≤4R fails: 145 is greater than 144. Families of examples make rank/R grow without bound.

The proofs here establish the correct power scale: rank is always at most 2 times R√R, and some families require growth of that order. Thus the exponent 3/2 is best possible. The uniform multiplier two is also best possible, attained by a single edge. For large rank, the sharp asymptotic multiplier is now proved to be (2/3)^(3/2), approximately 0.54433. The result's historical novelty remains a separate question.

The key proof idea is to distribute limited weight over links, with each dot allowed at most one unit in total. The new step accounts for both this distribution and the links left over. Keeping both contributions avoids the slack in the earlier argument. A determinant argument connects rank to such a distribution. The result is an analytical bound for every graph.

The harmonic score weights links using the sum of their endpoints' neighbor counts. Its proof keeps matching weight among dots with fewer neighbors, then assigns an effective weight to each remaining dot. Charging their links directly gives the best possible leading coefficient with a fixed error, even as matching size grows. Published graph families attain that coefficient; the contribution being assessed is the lower-bound proof.

Final checks include a [global adversarial proof read](research/overnight-final-global-adversarial-review.md), an [independent priority assessment](research/overnight-polylog-final-priority-assessment.md), and the [final report](research/OVERNIGHT-FINAL-REPORT.md). These preserve the limits on review coverage and novelty.

## Manuscript status

[Randić and harmonic bounds for fractional matchings](output/pdf/manuscript.pdf) is a research draft with proofs, constructions, finite witnesses, and references. The [LaTeX source](manuscript.tex), [Randić proof](CONSTANT-ONE.md), and [harmonic proof](HARMONIC-BOUND.md) are also readable directly on GitHub.

**It is not yet submission-ready.** Publication priority remains unconfirmed, and the draft has not received external human review or proof-assistant verification. The result should be described as a proved deduction in this checkpoint with unresolved novelty, not a verified first-ever solution.

**Overnight checkpoint:** the user reopened the direction, and a substantive strengthening now proves the general constant-one inequality, including fractional matchings. Three delegate roles checked the proof; exact finite diagnostics checked all 33,868 labeled graphs through order six. The [overnight plan](research/OVERNIGHT-PLAN.md) and reports preserve the derivation, rejected shortcuts, and checks. The paper also contains the stronger asymptotic estimate R≥1+(3/2)ν_f^(2/3)−√(1+3ν_f^(2/3)).

The second [checkpoint](research/OVERNIGHT-CHECKPOINT-2.md) proved the general harmonic bound with its optimal asymptotic coefficient, after a separate adversarial review. The [third checkpoint](research/OVERNIGHT-CHECKPOINT-3.md) replaces the growing harmonic error by an absolute constant. A [restricted Randić theorem](research/overnight-asymptotic-next.md) reaches the known family coefficient when a sublinear hub set accounts for almost all edges across a partition. That result has an [independent mathematical review](research/overnight-structural-review.md) and [literature comparison](research/overnight-structural-literature.md); the unrestricted coefficient is settled by the later paid-edge theorem above. The [reviewed fixed-selection counterexample](research/overnight-selected-budget.md) rules out one proposed transfer step without refuting that conjectured coefficient.

The [earlier audit](research/NOVELTY-AUDIT-DECISION.md) remains relevant to inherited constructions and rank ingredients. The stronger proof supersedes its decision against further mathematical work, but does not establish originality or authorize submission. The overnight campaign is complete; all delegates finished and no owned numerical search remains. The saved heartbeat configuration is paused after an automation-tool failure; app-level readback remains unavailable. See the [final report](research/OVERNIGHT-FINAL-REPORT.md) for results, review coverage, resource accounting and shutdown evidence. **To be continued:** the bounded one-third correction and historical priority remain unresolved.

The [finite-error supplement](research/overnight-harmonic-finite-envelope.md) now improves the conservative harmonic error to **185/6**, with [independent review](research/overnight-harmonic-finite-envelope-review.md). It also proves that the optimal additive error is at least **31/8**. An exact [68-vertex certificate](data/harmonic-witness-verification.json) disproves error 3. The manuscript and PDF include this stronger proof and a 31/8 lower obstruction; the original supplement and its checks are captured in [checkpoint 4](research/OVERNIGHT-CHECKPOINT-4.md).

A further [extended family theorem](research/overnight-harmonic-family-extension.md), with [independent audit](research/overnight-harmonic-family-extension-review.md), proves that **31/8 is exactly optimal within a specified family**: an even matching core of size a≥b+1 fully joined to b arbitrary hubs, with arbitrary independent satellites adjacent to hubs. A connected full-rank sequence approaches this deficit. This does not determine the best constant for all graphs.

A seeded [outside-family exploration](research/harmonic-outside-search-plan.md) evaluated 4,443 local moves across 18 starts and found no improvement over the starting scores. The [exact run record](research/harmonic-outside-search-run.json) preserves the seeds and rational values. This narrow negative result is not a proof of a universal 31/8 bound.

The [local-payment ledger](research/overnight-local-payment-peeling.md) and [its audit](research/overnight-local-payment-peeling-review.md) establish a terminal index comparison and controlled first-wave loss. A subsequently [reviewed layered obstruction](research/overnight-payment-cascade.md) shows that repeating this particular deletion rule can lose almost all matching mass. It closes that proof route under the current hypotheses; it does not refute the broader sharp-constant conjecture. [Checkpoint 6](research/OVERNIGHT-CHECKPOINT-6.md) records the integration and current boundaries.

The [weighted harmonic criterion](research/overnight-harmonic-universal-route.md), independently [audited](research/overnight-harmonic-universal-route-review.md), extends the sharp 31/8 bound beyond matching-core graphs: a set of b≥3 hubs must have original degrees at least 4b², while its complement may have arbitrary edges of maximum internal degree at most b². No universal partition theorem is claimed. A separate [pointwise-admission obstruction](research/overnight-adaptive-admission.md) rules out another Randić transfer rule, while leaving globally budgeted batch admission open. See [checkpoint 7](research/OVERNIGHT-CHECKPOINT-7.md).

## Agent-assisted research workflow

The initial research round used one lead and three parallel delegates, followed by targeted follow-up checks. The reopened overnight round reused three bounded roles: a constant-one proof reviewer, a harmonic-index researcher who independently challenged the split proof, and an extremal/literature researcher who independently derived the same positivity certificate. The [overnight plan](research/OVERNIGHT-PLAN.md) records their actual assignments and report ownership. Each delegate owned separate report files; the lead integrated the accepted findings and published the repository.

| Role | Actual contribution | Evidence |
| --- | --- | --- |
| Research lead | Selected targets, developed the complementary-weight constant-one proof, integrated certificates, manuscript, and visualization | [Main proof](CONSTANT-ONE.md), [families](STRONGER-RESULT.md) |
| Literature researcher | Located published windmill and corona constructions; checked definitions, the classical edge bound, and the matching conjecture's wording | [Prior-art report](research/literature-independent.md) |
| Mathematical reviewer | Independently inspected registry records and graph data, derived rank certificates, and challenged the general and bipartite proofs | [Review report](research/review-independent.md) |
| Exploration mathematician / certificate engineer | Investigated a separate bipartite-corona construction, checked a deterministic parameter range, and audited the stronger proof | [Exploration report](research/exploration-independent.md) |

The sequence was: preserve the source statements; check prior art; explore structural graph families; derive an analytical proof; request adversarial review; verify explicit witnesses by exact algebra and a separate finite-field rank calculation; integrate only supported claims. Agent agreement was not treated as proof. Finite computations certify the saved examples; the written argument establishes the universal theorem.

All delegates inherited the session's default model without overrides. Exact provider/model identifiers were unavailable in the collaboration records, so no specific model version is claimed. These were independent agent checks, not external human refereeing. The [round record](research/round-2.md) preserves the briefs, ownership, limits, and outcome.

## Exact counterexamples

The work began with a structural screen of the Duhamel–Cazenave registry. The following witnesses refute **three distinct inequalities across six syntactic rows** marked open in the preserved snapshot:

| Inequality | Registry rows | Exact witness |
| --- | --- | --- |
| rank(A) ≤ 3R | #1128, #6055 | Historical 72-vertex clique-corona: 72 > 70.5 |
| rank(A) ≤ (2+√2)R | #6072 | The generalized windmill below refutes this too |
| rank(A) ≤ 4R | #881, #1140, #7778 | 147 vertices: rank145 > 4R=144 |

A nonsingular 176-vertex witness has rank176, R=22216/507 and rank−4R=368/507>0. A separately explored bipartite-corona family also gives unbounded rank/R. No global minimum-order claim is made.

## Validity and novelty

The proofs and saved certificates passed independent agent review. No proof-assistant verification or human referee acceptance is claimed. The generalized windmill was published in 2024; the initial clique-corona index formula was published in 2022. The sources are credited, and our rank deductions are distinguished from those authors' statements.

The complementary-weight proof implies the stronger suggested c=1 after Conjecture 9 in [Akbari et al., arXiv:2402.12884v2](https://arxiv.org/abs/2402.12884v2), for all graphs and even with fractional matching number. The earlier checkpoint proved only c=2^(−1/3) generally and c=1 on bipartite graphs. A bounded search did not establish whether this short deduction appeared subsequently, so **publication priority and novelty remain unconfirmed**. This is a reproducible research checkpoint, not a paper submission or an award claim.

## Reproduce

Python 3, standard library only:

```sh
python3 verify.py
python3 verify_extensions.py
python3 verify_constant_one.py --max-n 6
python3 verify_harmonic_witness.py
python3 research/exploration-check.py
```

The fixed-witness verifiers check explicit edge lists, connectivity, every degree-weight contribution, and integer inverse or determinant certificates, plus finite-field elimination. The new constant-one diagnostic instead enumerates small labeled graphs with rational rank, exact double-cover matching, and rational lower intervals for radicals. Exact values and SHA-256 hashes are saved under data/. The two main verifiers reject optimized Python, which would disable assertions. They regenerate fixed witnesses; they are not arbitrary-certificate ingestion services. The universal inequality is proved analytically; finite verification is for the explicit examples.

Optional visual checks require Playwright and Chrome: `node test_ui.cjs`. The explanation itself has no external dependencies. The manuscript compiled successfully in the built-in LaTeX editor. The current PDF was exported with Tectonic and every rendered page was visually inspected. With Tectonic available, reproduce it with `tectonic --outdir output/pdf manuscript.tex`.

## Evidence

- [Constant-one proof audit](research/overnight-constant-one.md) and [independent split review](research/overnight-split-review.md)
- [Fresh-context proof audit](research/overnight-fresh-referee.md)
- [Exact diagnostic review](research/overnight-verifier-review.md) and [enumeration receipt](data/constant-one-verification.json)
- [Stronger-result literature audit](research/overnight-constant-one-literature.md)
- [Harmonic proof review](research/overnight-harmonic-review.md), [sharp-constant review](research/overnight-harmonic-constants-review.md), and [literature audit](research/overnight-harmonic-literature.md)

- [Independent mathematical review](research/review-independent.md)
- [Independent prior-art audit](research/literature-independent.md)
- [Exploration report](research/exploration-independent.md)
- [Source provenance](data/provenance.json) and [exact registry records](data/source-rows.json)
- [Finite certificates](data/extensions-verification.json)
- [Initial proof checkpoint](PROOF.md) and [research round](research/round-2.md)

The source CSV has 305,755 rows. This was a structural screen of selected statements, not an exhaustive assessment. Equivalent expressions are counted once. A bounded seeded local search was used in the overnight campaign. No paid compute, recurring numerical pool, external contact, or submission was used. The completed overnight campaign used bounded proof work with explicit process and numerical-budget limits.
