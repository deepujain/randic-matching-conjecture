# Adjacency rank and the Randić index

Every finite simple graph satisfies

\[
\operatorname{rank}(A)\le2\sqrt2\,R^{3/2},\qquad \nu(G)\le\sqrt2\,R^{3/2}.
\]

Here R is the ordinary Randić index, A the ordinary adjacency matrix, and ν the maximum matching size. Explicit connected graphs with nonsingular adjacency and perfect matchings show that the power **3/2 cannot be lowered**. The general rank constant 2√2 is not claimed optimal. For bipartite graphs, the constants improve to 2 and 1 respectively.

**[Visual explanation](https://deepujain.github.io/graph-conjecture-lab/)** · [Self-contained proof](FRACTIONAL-BOUND.md) · [Extremal families](STRONGER-RESULT.md) · [Manuscript source](manuscript.tex)

![Graph counterexample and research summary.](data/visual-checkpoint.png)

## What the proof does

A weighted-edge certificate of total mass F satisfies F²≤Rm. A matching supplies F=ν; a nonsingular principal minor supplies F=rank(A)/2. Combining this with the classical estimate m≤2R² proves the bounds. A matched construction has rank of order t³ and R of order t², proving the exponent is optimal. Its bipartite double cover preserves that obstruction. The earlier [degree-threshold proof](UPPER-BOUND.md) is retained as an independent, weaker route.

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

Optional visual checks require Playwright and Chrome: `node test_ui.cjs`. The explanation itself has no external dependencies. The manuscript compiled successfully in the built-in LaTeX editor; no exported PDF is included.

## Evidence

- [Independent mathematical review](research/review-independent.md)
- [Independent prior-art audit](research/literature-independent.md)
- [Exploration report](research/exploration-independent.md)
- [Source provenance](data/provenance.json) and [exact registry records](data/source-rows.json)
- [Finite certificates](data/extensions-verification.json)
- [Initial proof checkpoint](PROOF.md) and [research round](research/round-2.md)

The source CSV has 305,755 rows. This was a structural screen of selected statements, not an exhaustive assessment. Equivalent expressions are counted once. No stochastic search, paid compute, recurring numerical pool, external contact, or submission was used.
