# Adjacency rank and the Randić index

Every finite simple graph satisfies

\[
\operatorname{rank}(A)\le2\sqrt2\,R^{3/2},\qquad \nu(G)\le\sqrt2\,R^{3/2}.
\]

Here R is the ordinary Randić index, A the ordinary adjacency matrix, and ν the maximum matching size. Explicit connected graphs with nonsingular adjacency and perfect matchings show that the power **3/2 cannot be lowered**. The general rank constant 2√2 is not claimed optimal. For bipartite graphs, the constants improve to 2 and 1 respectively.

**[Visual explanation](https://deepujain.github.io/graph-conjecture-lab/)** · [Self-contained proof](FRACTIONAL-BOUND.md) · [Extremal families](STRONGER-RESULT.md) · [Paper PDF](output/pdf/manuscript.pdf) · [Manuscript source](manuscript.tex)

![Graph counterexample and research summary.](data/visual-checkpoint.png)

## What the proof does

A weighted-edge certificate of total mass F satisfies F²≤Rm. A matching supplies F=ν; a nonsingular principal minor supplies F=rank(A)/2. Combining this with the classical estimate m≤2R² proves the bounds. A matched construction has rank of order t³ and R of order t², proving the exponent is optimal. Its bipartite double cover preserves that obstruction. The earlier [degree-threshold proof](UPPER-BOUND.md) is retained as an independent, weaker route.

## Problem and solution in plain words

Think of a graph as dots joined by links. The Randić index R adds a score for each link, giving smaller scores to links between dots that have many neighbors. Adjacency rank measures how many linearly independent rows there are in the graph's connection table. The question is how large that rank can be when R is fixed.

Some proposed answers said rank is at most a fixed multiple of R. An exact 147-dot example has rank 145 and R=36, so even the proposed bound rank≤4R fails: 145 is greater than 144. Families of examples make rank/R grow without bound.

The proofs here establish the correct power scale: rank is always at most 2√2 times R√R, and some families require growth of that order. Thus the exponent 3/2 is best possible. This does not determine the best general multiplicative constant or establish that this result is new to the literature.

The key proof idea is to distribute limited weight over links, with each dot allowed at most one unit in total. A determinant argument turns rank into such a distribution. Two elementary inequalities then connect its total weight to R and the number of links. This gives a bound for every graph, rather than evidence from examples alone.

## Manuscript status

[Weighted-edge bounds for adjacency rank and the Randić index](output/pdf/manuscript.pdf) is a three-page research draft with proofs, constructions, finite witnesses, and references. The [LaTeX source](manuscript.tex) and [main proof](FRACTIONAL-BOUND.md) are also readable directly on GitHub.

**It is not yet submission-ready.** Publication priority remains unconfirmed, and the draft has not received external human review or proof-assistant verification. The result should be described as a proved deduction in this checkpoint with unresolved novelty, not a verified first-ever solution.

**Targeted audit decision: no-go for novelty promotion or a larger experiment campaign; retain as a candidate short note.** The [completed audit](research/NOVELTY-AUDIT-DECISION.md) found specific prior art for the rank-to-fractional-matching step (2022) and the both-parts-matched construction (2003), now credited in the manuscript. No duplicate of the central weighted matching inequality was located, but one recent citing paper was inaccessible in full text and broader coverage remains incomplete. This is neither certified originality nor grounds to label the entire result a rediscovery.

The [skeptical assessment](research/REFEREE-VERDICT.md) recommends retaining the mathematics while holding submission. A fresh proof audit found no error; the main publication blocker is whether the matching bound is already known. The agent workflow and number of registry rows are not mathematical novelty. The review also identified finite improvements from the already cited edge bound: ν²≤2R³−R² and rank(A)²≤8R³−4R², now included in the manuscript. No further broad experiment campaign is justified by this review alone.

## Agent-assisted research workflow

The research round used one lead and three parallel delegates, followed by targeted follow-up checks. Each delegate owned separate report files; the lead integrated the accepted findings and published the repository.

| Role | Actual contribution | Evidence |
| --- | --- | --- |
| Research lead | Selected targets, developed the stronger weighted-edge proof and full-rank family, integrated certificates, manuscript, and visualization | [Main proof](FRACTIONAL-BOUND.md), [families](STRONGER-RESULT.md) |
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

The upper-bound argument implies the constant-existence statement of Conjecture 9 in [Akbari et al., arXiv:2402.12884v2](https://arxiv.org/abs/2402.12884v2) with c=2^(−1/3). It also proves the stronger suggested c=1 for bipartite graphs, where that coefficient is best possible; the general c=1 remains unproved here. A bounded search did not establish whether this short deduction appeared subsequently, so **publication priority and novelty remain unconfirmed**. This is a reproducible research checkpoint, not a paper submission or an award claim.

## Reproduce

Python 3, standard library only:

```sh
python3 verify.py
python3 verify_extensions.py
python3 research/exploration-check.py
```

The verifiers check explicit edge lists, connectivity, every degree-weight contribution, and integer inverse or determinant certificates, plus finite-field elimination. Exact values and SHA-256 hashes are saved under data/. The two main verifiers reject optimized Python, which would disable assertions. They regenerate fixed witnesses; they are not arbitrary-certificate ingestion services. The universal inequality is proved analytically; finite verification is for the explicit examples.

Optional visual checks require Playwright and Chrome: `node test_ui.cjs`. The explanation itself has no external dependencies. The manuscript compiled successfully in the built-in LaTeX editor. The PDF was exported with Tectonic and all three rendered pages were visually inspected. With Tectonic available, reproduce it with `tectonic --outdir output/pdf manuscript.tex`.

## Evidence

- [Independent mathematical review](research/review-independent.md)
- [Independent prior-art audit](research/literature-independent.md)
- [Exploration report](research/exploration-independent.md)
- [Source provenance](data/provenance.json) and [exact registry records](data/source-rows.json)
- [Finite certificates](data/extensions-verification.json)
- [Initial proof checkpoint](PROOF.md) and [research round](research/round-2.md)

The source CSV has 305,755 rows. This was a structural screen of selected statements, not an exhaustive assessment. Equivalent expressions are counted once. No stochastic search, paid compute, recurring numerical pool, external contact, or submission was used.
