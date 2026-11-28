# Source comparison: binary rectangle rounding and cross-edge stability

Written 2026-11-28. **Treat the matrix rounding step as an elementary
corollary of classical column-subset approximation, with a directly
proved finite refinement; do not advertise it as a new general matrix
method.** The factor-four bound follows from an explicit classical
real-column projection bound and elementary binary rounding. The exact
refinement 4g-2g^2/c was not located verbatim in this bounded check,
and its historical priority remains unconfirmed.

The graph-specific conclusion is separate: the accepted sharp Randić
proof supplies spectral concentration for a particular original cross
graph. Combining that input with rounding gives its o(c) complete
bipartite edit approximation. This does not classify the whole graph
or make the underlying matrix approximation problem new.

Only this report was written. Exactly two new targeted search-engine
queries were used, after checking existing logs. No numerical process,
core edit, publication, submission or contact was performed. No novelty
guarantee or external human peer review is claimed.

## Local artifact and comparison target

The inspected matrix source is `overnight-randic-rectangle-stability.md`,
SHA-256 `dcbbd6548eb74870721965f505653522caee5bbcbcac1179d7bf5de7d331e359`.
Its independent mathematical audit has SHA-256
`b9bd1a855028b9bd0312655ff240341eb7fd1b7b53edc147d423bb72c13ab0e3`.
For a nonzero zero-one matrix M, c=||M||_F^2 and
g=c-sigma_1^2, the proved statement is

    min_(nonempty I,J)||M-1_I 1_J^T||_F^2
       <=4g-2g^2/c<=4g.

Its pivot neighborhood is a row of the actual matrix. Row selection
uses a squared-row-norm-weighted projection average, followed by
thresholding the row intersection fraction at one half.

## 1. A classical real CSS bound already implies the factor four

[Dan, Hansen, Jiang, Wang and Zhou, *Low Rank Approximation of Binary
Matrices: Column Subset Selection and Generalizations*, MFCS 2018,
DOI 10.4230/LIPIcs.MFCS.2018.41](https://doi.org/10.4230/LIPIcs.MFCS.2018.41)
was opened through its publisher record and its complete
[primary proceedings PDF](https://d-nb.info/1365948501/34).
Printed page 41:3, equations (2)-(4), explicitly distinguishes real
column-subset selection from binary factorization. Equation (4) states
the classical real CSS squared-Frobenius factor k+1 relative to best
real rank-k approximation. The bibliography attributes the classical
CSS bounds to Deshpande--Rademacher--Vempala--Wang (SODA 2006)
and Gu--Eisenstat (1996). Those original papers were not separately
opened in this round; the exact displayed bound in the inspected
proceedings body is the source evidence used here.

Here is our direct deduction, rather than an attributed quotation of
an unstated binary theorem. Apply that real bound with k=1 to M^T.
There is an actual nonzero row x_r of M such that projecting all
rows onto its span has total squared error at most 2g. Nonzero
selection can be ensured: any nonzero row gives error less than c;
if 2g<c a zero pivot cannot attain the guarantee, while if 2g>=c
the best nonzero pivot already suffices.

Because x_r is binary, the projection coefficients are
t_i=<x_i,x_r>/||x_r||^2 in [0,1]. Rounding each coefficient
to zero or one at one half changes its projection approximation
into a rectangle. Row by row its binary edit cost is at most twice
its projection residual, by the same elementary two-case calculation
in the local proof. Thus the total edit cost is at most 4g.
The pivot itself is kept, so the rectangle is nonempty.

Accordingly the factor-four spectral-to-rectangle guarantee is an
immediate corollary of a classical real CSS bound and this short
rounding observation. A claim of a new general factor-four theorem
would be poorly positioned even if no source writes it with these
exact graph symbols.

The stronger 4g-2g^2/c form retains the exact weighted projection
average c-sum sigma_l^4/c before rounding, and then uses
sum sigma_l^4>=sigma_1^4. This is closely aligned with rank-one
volume sampling and elementary spectral identities. This round did
not verify an earlier statement with that exact negative correction;
it also found no basis to claim the refinement historically new or
the factor four optimal. Keeping a self-contained proof is useful,
but the refinement should remain a technical detail rather than a
separate methodological headline.

## 2. The half-intersection rounding rule itself is established

[Koyuturk, Grama and Ramakrishnan, *Compression, Clustering and Pattern
Discovery in Very High Dimensional Discrete-Attribute Datasets*,
author-hosted primary PDF](https://people.cs.vt.edu/naren/papers/Proximus_TKDE.pdf)
was opened directly. Its Section III.A defines binary rank-one error
as the number of differing entries. On printed page 5, equation (4),
the selected-row indicator is one precisely when twice the row's
intersection with the chosen binary pattern is at least the pattern
size. This is exactly the local half-neighborhood rule.

That passage establishes direct prior art for the rounding decision,
not the local spectral-gap error formula. Its alternating heuristic
also does not imply that an arbitrary local optimum has the spectral
guarantee. The present mathematical deduction uses the globally
guaranteed projection pivot first and only then performs rounding.

## 3. Binary-OPT approximation ratios are a different benchmark

[Fomin, Golovach, Lokshtanov, Panolan and Saurabh, *Approximation
Schemes for Low-rank Binary Matrix Approximation Problems*, ACM
Transactions on Algorithms 16(1), Article 12 (2019), author-hosted
primary PDF](https://sites.cs.ucsb.edu/~daniello/papers/binaryApproximationSchemesTALG.pdf)
was inspected in its prior-work section. It records earlier rank-one
binary approximation algorithms, including Shen--Ji--Ye (2009) and
the best-input-column approach attributed to Jiang et al. (2014).

These approximation guarantees are relative to the optimal **binary**
rank-one error. That optimum is at least the best real rank-one error
g, so a constant-factor binary-OPT guarantee alone does not imply a
constant times g; the comparison direction would be wrong. The
factor-four deduction above deliberately uses the explicit *real*
CSS estimate, followed by rounding. This distinction prevents a
misleading attribution or a false shortcut.

## 4. What the graph application adds, and what it does not

The accepted local sharp-Randić stability theorem supplies
c-sigma_1^2=o(c) for the original cross-edge matrix defined by
its degree thresholds, together with c~2^(4/3)F^(4/3).
The matrix rounding result then gives a single rectangle within o(c)
symmetric-difference entries. The additional original cross-volume
conclusion permits its column side to be restricted to the stated
low-degree set. Those inputs are graph-specific deductions, rather
than consequences of binary matrix approximation by itself.

The appropriate positioning is therefore a Randić extremal-stability
corollary using an elementary, classically motivated rounding lemma.
No inspected matrix theorem directly supplies the preceding Randić
spectral concentration. Conversely, giving a new graph input does
not make the general rank-one rounding machinery new. Literature
priority for the exact graph-specific consequence remains unconfirmed.

The cross-edge edit statement permits both additions and deletions.
It neither determines the two side sizes individually nor controls
all internal edges, preserves matching mass under those hypothetical
edits, compares indices after editing, or classifies the full graph.
No algorithmic runtime, optimality, or practical performance claim
is warranted by the symbolic existence lemma alone.

## Search receipt and limits

Existing Randić novelty, coefficient-one, structural and sharp-priority
query logs were checked first. No existing binary-rank-one query was
found. Exactly the following two new queries were then issued:

```text
"binary matrix" "rank-one" "Frobenius" approximation rounding
"binary" "rank-one" "singular value" rectangle approximation factor
```

The concrete primary leads above were followed by opening their
existing URLs and finding the relevant equations and theorem bodies;
no third search query was issued. This was not exhaustive coverage
of volume sampling, bicluster editing, Boolean factorization, all
spectral stability papers or equivalent formulations. The original
2006 and 1996 CSS sources and an exact historical occurrence of
4g-2g^2/c remain unchecked here. Search misses are not evidence
of absence.

## Disposition

Retain the short proved matrix lemma for transparency and attribute
its CSS/projection and half-threshold precedents. Present the Randić
cross-edge consequence as the application-specific statement, with
its scope explicit. Do not count the general factor-four rounding
as an independently certified new research contribution. This source
comparison does not invalidate the accepted mathematics or establish
that the full Randić theorem is a rediscovery.
