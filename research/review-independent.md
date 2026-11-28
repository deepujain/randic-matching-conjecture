# Independent mathematical review

**Verdict: PASS for the baseline counterexamples and the coefficient-below-four obstruction.** No substantive mathematical defect was found in the initially supplied `PROOF.md` or in the two fixed-witness algorithms of `verify.py`. Independent examination of the new generalized-windmill and bipartite-corona constructions additionally establishes that **no finite universal coefficient exists**. The rational windmill sequence gives the stronger exponent obstruction stated below. These are mathematical conclusions, not novelty or publication-priority conclusions.

Scope: one bounded independent review of the round-2 baseline identified by the lead as commit `b9bd585`, plus the subsequently assigned algebraic review of the two new families. I read the proof and checker, checked the saved witnesses independently without importing or running `verify.py`, compared the selected registry rows against the recovered complete CSV, and consulted the primary papers. I edited only this review. The new exploration checker and the lead's eventual integrated source are outside this code-review verdict.

## Definitions and source fidelity

[Cazenave, arXiv:2611.03879v1, §1](https://arxiv.org/html/2611.03879v1#S1) specifies connected simple undirected graphs with at least two vertices, ordinary adjacency rank, and the ordinary Randić sum over unordered edges. These conventions agree with the baseline. Neither the cited setting nor the selected rows imposes bipartiteness or regularity.

I independently SHA-256 hashed `the recovered complete source CSV`. Its digest is `0fe17238cd725ea6237bb24d18c6da48e9d17488b26d79c682ed8c8bcad46aec`, exactly the recorded value. A streaming CSV parse found 305,755 rows, including 14,150 marked `ouverte`. All eight complete records in `data/source-rows.json` matched their corresponding CSV records exactly, with no duplicate selected ID. This comparison uses the recovered CSV supplied by the lead; it does not independently authenticate the original network transfer or repeat the ZIP CRC check.

I also parsed the prefix expressions independently. They give:

| Registry rows | Mathematical statement |
| --- | --- |
| #1128 and #6055 | rank(A) ≤ 3R |
| #6072 | rank(A) ≤ (2+√2)R |
| #881, #1140 and #7778 | rank(A) ≤ 4R |

For #7778, `(2√R)²=4R` is valid since R is positive here. Equivalent rows are repeated syntax, not separate mathematical discoveries. Status is a fact about this archived CSV, not a claim about subsequent resolutions. The repository currently preserves the selected records and complete-CSV digest rather than the complete CSV; reproducing the entire extraction therefore requires obtaining the source again or retaining the recovered CSV elsewhere.

## Baseline derivation from graph definitions

In the corona of any graph H on k vertices with one private leaf per vertex, the adjacency matrix in core/leaf order is `[[B,I],[I,0]]`. The proposed integer inverse `[[0,I],[I,-B]]` multiplies to the identity on either side. Thus every such corona has real rank 2k, regardless of B.

An alternative rank certificate does not use that inverse: each leaf row forces its core column in every nonzero determinant permutation. All core columns are then occupied, so each core row must use its own leaf column. There is exactly one nonzero permutation, comprising k transpositions, with determinant `(−1)^k`. This independently proves nonsingularity for both saved clique-corona witnesses.

For H=K_k the k core degrees are k and the leaf degrees are one. Consequently the k(k−1)/2 core edges contribute (k−1)/2 and the k pendant edges contribute √k. The resulting `R=(k−1)/2+√k` is exact.

For k=36, the saved graph has 72 vertices and 666 edges; rank=72 and R=47/2, giving rank−3R=3/2. For k=144 it has 288 vertices and 10,440 edges; rank=288 and R=167/2. Since `(288−2R)/R=242/167>0` and `242²−2·167²=2786>0`, it violates the coefficient 2+√2. These are valid counterexamples in the stated source class.

The claimed k≥30 threshold within this family is also exact. The strict coefficient-three inequality is equivalent to `k+3>6√k`, and, since both sides are positive, to `k²−30k+9>0`. Its roots are `15±6√6`; the lower root lies between zero and one, and the upper root between 29 and 30. Hence precisely the integers k≥30 qualify among k≥2. This says nothing about the smallest counterexample among all graphs.

The ratio is `4k/(k−1+2√k)`, strictly below four for every k≥2 and approaching four. A constructive version of the baseline obstruction is to take k=t² with integer t≥2. Then

    0 < 4 − rank/R = (8t−4)/(t²+2t−1) < 8/t.

For any real c<4, choosing t>8/(4−c) proves rank/R>c. Thus the baseline family excludes every coefficient below four but does not itself exclude four.

## Independent exact checks and checker assessment

My independent standard-library check read the saved edge lists, checked strict integer endpoint labels, canonical unordered edges, uniqueness, exact clique/leaf adjacency, degrees and connectivity, and summed every edge weight using `Fraction` and exact square-root tests. It used the forced determinant-permutation argument above rather than the supplied Gaussian elimination. It matched all recorded numerical quantities and these saved-byte hashes:

| Witness | SHA-256 |
| --- | --- |
| `data/witness-36.json` | `909f4499469ead7918812bec153b0a3a13835d81c23c67ed0659f0f649fcffa0` |
| `data/witness-144.json` | `a937f08295ae301b696029e3bf5e66f1579cd85023a7bbb6db5bdf99a834f914` |

Source review of `verify.py` confirms that checking AC=I is sufficient for full rank; checking CA separately is unnecessary. Its elimination over the prime 101 is exact, and full modular rank of an integer matrix implies nonzero integer determinant and full real rank. The Randić summation uses actual edge degrees, rather than assuming the closed formula. The irrational comparison has the necessary positive-sign check before squaring.

Limits: the checker deliberately handles the two generated square-parameter witnesses, not arbitrary graphs or every k. Its `assert`-based checks require ordinary Python execution: `python -O` or `PYTHONOPTIMIZE` disables assertions. Its main program regenerates and overwrites its witness/output files; my review instead inspected the previously saved bytes without rewriting them. Neither feature invalidates the documented ordinary invocation, but it should not be presented as a general, immutable certificate-ingestion service.

One minor wording correction is appropriate: call 2+√2 the **larger coefficient**, rather than a stronger inequality than coefficient three. Increasing the coefficient weakens the upper-bound statement while making a counterexample harder to obtain. This is not a defect in the calculation.

## New family: independent generalized-windmill audit

The construction is already present in [Akbari et al., *Lower bounds for the Randić index in terms of matching number*, §5, proof of Proposition 7](https://arxiv.org/html/2402.12884#S5): a complete bipartite graph with a perfect matching added in its even class. The paper uses an odd other class. The parameters below satisfy that restriction. Its existing construction and Randić calculation require attribution; I make no novelty claim for the adjacency-rank consequence.

Let the matched class have even size a≥2 and the other class have size b≥1. Let P be the a-by-a perfect-matching permutation matrix and J the a-by-b all-ones matrix. Then

    A = [[P,J],[Jᵀ,0]],   P²=I,   P·1=1.

Invertible block elimination reduces A to `diag(P,−JᵀPJ)=diag(P,−a J_b)`. The second block has rank one, so rank(A)=a+1. The a matched-class vertices have degree b+1, the other b vertices degree a, and

    R = a/[2(b+1)] + ab/√(a(b+1)).

This is a direct derivation, not an inference from matching number.

For an additional independent exact rank check, use the principal minor on the a matched vertices and one other vertex. The integer matrix `C=[[aP−J_a,1],[1ᵀ,−1]]` satisfies `M C=aI`, proving rank at least a+1. The b−1 differences between other-class unit vectors are independent null vectors of the complete adjacency matrix, proving rank at most a+1. I checked this scaled inverse multiplication and these null vectors for (a,b)=(140,3) and (144,3), constructing the edge lists independently in memory. I also independently summed their edge contributions as rational coefficients of square roots. No artifact or shared implementation was modified.

The 143-vertex case (140,3) has 490 edges, rank 141, and `R=35/2+3√35`. Its coefficient-four excess is `71−12√35>0` because both terms are positive and `71²−144·35=1`. The 147-vertex case (144,3) has 504 edges, rank 145 and R=36, giving rational excess one. Neither example establishes global minimum order.

The lead's sequence a=t⁴, b=t²−1, with even integer t≥2, is valid: rank=t⁴+1 and `R=t³+t²/2−t`, so rank/R is unbounded. At t=6 the exact values are rank 1297 and R=228.

The stronger rational sequence supplied subsequently is also valid. For even integer s≥2, set a=s³ and b=s−1. Then √(a(b+1))=s², and

    rank = s³+1,   R = 3s²/2−s.

Consequently rank/R grows asymptotically as 2s/3. More generally, for every fixed real p<3/2,

    rank/R^p = [(1+s⁻³)/(3/2−s⁻¹)^p] · s^(3−2p) → +∞.

The bracket approaches the positive constant `(3/2)^(−p)` and the exponent of s is positive. Thus **for each fixed C>0 and p<3/2, a member violates rank(A)≤C R^p**. This includes all fixed linear coefficients. It neither establishes a universal upper bound at p=3/2 nor determines its optimal constant. The existing coefficient-four registry rows are therefore refuted by this new family, although they were not refuted by the original clique-corona argument.

## Distinct bipartite-corona algebra

For `(K_{a,b})∘K_1`, the same general corona inverse gives rank `2(a+b)`. Counting the three edge types yields

    R = ab/√((a+1)(b+1)) + a/√(b+1) + b/√(a+1).

Fix a=m²−1 with integer m≥2 and let b tend to infinity. Dividing numerator and denominator by b gives rank/b→2 and R/b→1/m, hence rank/R→2m. Choosing arbitrarily large m proves unbounded rank/R even among graphs with nonsingular adjacency matrices. This iterated-parameter argument is sufficient; it does not assume uniform convergence in m. For the proposed rational example (a,b)=(8,224), direct substitution gives rank 464, `R=5176/45` and `rank−4R=176/45>0`. I checked this algebra, not a saved new witness or its exploration-checker implementation.

## Full-rank strengthening: match both bipartite classes

The lead's subsequent construction also passes independent algebraic review. Let a,b be positive even integers, and add a perfect matching inside each class of K_{a,b}. Its adjacency matrix is `[[P,J],[Jᵀ,Q]]`, where P and Q are the respective matching permutation matrices. Eliminating the invertible P block leaves the Schur complement `S=Q−aJ_b`. On the all-ones vector it acts by `1−ab`; on the orthogonal complement it acts as Q, whose eigenvalues are ±1. These invariant subspaces exhaust the space. Equivalently, the determinant lemma gives

    det A = det(P)det(Q)(1−ab) = (−1)^((a+b)/2)(1−ab).

Since a,b≥2, this is nonzero, and rank(A)=a+b. The union of the two within-class matchings is an explicit perfect matching of the entire graph. The degrees in the two classes are respectively b+1 and a+1, so the exact edge sum is

    R = a/[2(b+1)] + b/[2(a+1)] + ab/√((a+1)(b+1)).

For odd integer t≥3, take a=t³−1 and b=t−1. Both class sizes are even, and √((a+1)(b+1))=t². Substitution gives

    rank = n = t³+t−2,
    R = 3t²/2 − t − 3/(2t) + 3/(2t²) − 1/(2t³).

I independently checked this rational identity at t=3,5,7 with exact fractions as an arithmetic supplement to the symbolic derivation. In particular n/t³→1 and R/t²→3/2. Thus rank/R is unbounded, and for every p<3/2 the ratio rank/R^p is asymptotic to `(2/3)^p t^(3−2p)` and diverges. This strengthens the windmill exponent obstruction to graphs with both nonsingular adjacency matrices and an explicit perfect matching. It does not prove the general exponent-3/2 upper bound or establish novelty. No saved graph certificate for this additional family was available to this reviewer; this acceptance concerns the displayed construction and exact symbolic argument.

## Delivery limits

The baseline statements, saved witness identities and archived source-row correspondence pass this review. The new symbolic constructions and the stated exponent obstruction also pass. Their literature status is separate: a known family must be credited, and failure to locate a prior rank consequence cannot establish novelty. This is an independent agent review, not an independent human referee report or formal proof-assistant verification. The lead should validate any new saved certificate and integrated checker separately and update the earlier coefficient-four limitation to reflect the accepted stronger result.

## Final artifact-boundary review and execution

**Extended verdict: PASS** for the observed `STRONGER-RESULT.md` (SHA-256 `83b9a8b2b6af52bea75bc3ad3df6c061911a224d25e7c06512abe77a3bd820e4`) and `verify_extensions.py` (`937299b6462271367145c4b37ebaf2e7a606a80f6b55564951160a83b3b7feab`). This section closes the earlier exclusion of those new saved certificates. I read both files, ran the requested `python3 verify_extensions.py` successfully, then independently re-read its generated edge lists and report with a separate standard-library check. The three observed core/source identities were unchanged across execution and the independent check; `data/source-rows.json` was `5b167aa00f5b9c6267b8ee63d21fe3201798f264c55371032aa3006fa19de577`.

For the both-matched construction, the scaled inverse in the final proof is correct. With d=ab−1, multiplication of

    A=[[P,J],[Jᵀ,Q]],
    C=[[dP−bJ_a,J],[Jᵀ,dQ−aJ_b]]

gives top-left block `dI−bJ_a+bJ_a=dI` and top-right block `(1+d−ab)J=0`; the lower blocks agree by the same identities. Thus AC=dI. The checker multiplies this candidate inverse against the actual edge adjacency, which is a valid finite certificate independent of assuming the family formula. The windmill checker combines a nonzero principal minor with actual repeated hub rows, so it proves both rank bounds. Its Bareiss updates preserve exact divisibility, and the independent modular procedure correctly supplies the stated ranks. The corona inverse check is also valid.

My additional check verified strict integer endpoints, simple unordered edges, the complete intended edge set for each construction, connectivity, every edge's exact rational contribution, saved-file hashes, and the stated positive gaps. For windmill I used the scaled-minor inverse and hub-row equality instead of the program's Bareiss algorithm. For both-matched I independently built inverse entries from the partner involutions rather than from the program's adjacency matrix, verified every product entry, and checked that the two internal matchings cover each vertex exactly once. For corona I independently used the leaf-forced determinant permutation.

| Generated witness | Vertices / edges | Exact rank | R | rank−4R | SHA-256 |
| --- | --- | --- | --- | --- | --- |
| `witness-windmill-144-3.json` | 147 / 504 | 145 | 36 | 1 | `2b7947bce892acd45185620d85da51d45600afbade8c02eb08e4e390ff74d424` |
| `witness-both_matched-168-8.json` | 176 / 1,432 | 176 | 22216/507 | 368/507 | `2e4a71a97244f798fb6710a7527ac25fceaa7bce7181e29751e2edc2a9574b43` |
| `witness-corona-8-224.json` | 464 / 2,024 | 464 | 5176/45 | 176/45 | `91738e3e68768cc7e41c4749668d11de44118e4e01171160ef252c9697f1dded` |

The generated `data/extensions-verification.json` digest was `443e33b25a7c2a8bd4d2fbe9230a6ced022dc12552454aa74f884521cc1e70b9`. I again compared all three coefficient-four rows with the recovered complete CSV and checked their prefix formulas. `verify_extensions.py` itself asserts their open statuses but not their formula strings; the exact formula mapping is established by this independent source comparison. No incorrect mapping or certificate was found. The assertions-enabled-Python and output-regeneration limits noted above also apply to this checker. The inspected proof's statement that no exponent-3/2 upper bound was proved is superseded by the separately assigned, accepted proof below; this does not invalidate its earlier counterexamples.

## Subsequent self-contained upper bound: independent proof audit

**Proof verdict: PASS.** The lead subsequently supplied a new upper-bound argument for skeptical review. I checked every step independently. It needs no unproved conjecture, external edge-count theorem, or regularity assumption. Let G be a finite simple graph with m>0 edges, degrees d_v, ordinary Randić index R, adjacency matrix A, and largest adjacency eigenvalue ρ. Put `x_v=√d_v` and `S=Σ_{uv∈E}√(d_ud_v)`. Then

    xᵀx=2m,  xᵀAx=2S,  S≤mρ,
    m²≤R S,
    ρ²≤tr(A²)=2m.

The first inequality is Rayleigh's principle. The second is Cauchy–Schwarz applied to the edge-indexed sequences `(d_ud_v)^(−1/4)` and `(d_ud_v)^(1/4)`; every edge endpoint has positive degree. The last inequality follows because ρ² is one nonnegative summand in the sum of squared real eigenvalues. Therefore `m≤Rρ≤R√(2m)`, and dividing and squaring positive quantities yields

    m≤2R².

For any real D>0, let H contain the vertices of degree greater than D, put h=|H|, and let L be the other vertices. The degree sum gives `hD≤2m`, hence `h≤4R²/D`. Every edge of G[L] has both original endpoint degrees at most D, so its contribution to the original R is at least 1/D. If e_LL is the number of these edges, then `e_LL≤DR`.

Every matching contains at most h edges incident to H, since distinct matching edges use distinct H vertices. Its other edges are among the e_LL low-low edges. Consequently its maximum size ν satisfies

    ν≤h+e_LL≤4R²/D+DR.

For the rank bound, order H before L. Subtracting the embedded A_LL block from A leaves a matrix supported in the H rows or H columns; split it into an H-row-supported matrix and an H-column-supported matrix, each of rank at most h. Thus `rank A≤2h+rank A_LL`. Each individual undirected low-low edge contributes a matrix of rank two, so subadditivity gives `rank A_LL≤2e_LL`. Therefore

    rank A≤8R²/D+2DR.

Choosing D=2√R is legitimate because m>0 implies R>0. It gives

    ν≤4R^(3/2),
    rank A≤8R^(3/2).

The edgeless case, if included, has R=ν=rank A=0 and satisfies both inequalities separately. Isolated vertices otherwise cause no problem. In particular the proof applies to every graph in the original connected source class. All degree thresholds use the original graph degrees; no induced-subgraph degree substitution is needed.

Equivalently, the matching bound gives `R≥4^(−2/3)ν^(2/3)`, which supplies an explicit positive absolute constant in the weak existence-of-a-constant formulation of Conjecture 9 from the cited 2024 paper. It does not supply its suggested stronger constant one, improve the published nearly-perfect-matching bound, or establish novelty. That mathematical consequence follows from the proof regardless of historical priority and should be attributed cautiously after literature checking.

Combined with the both-matched rational sequence already reviewed, the rank bound establishes **optimal universal power exponent 3/2**: an upper bound exists with exponent 3/2 and constant eight, whereas no fixed positive constant works with any smaller nonnegative exponent. Neither argument determines the smallest constant at exponent 3/2. This proof acceptance is an explicit new boundary; the earlier artifact hashes refer to the versions inspected before this upper bound was integrated.

## Adversarial review of the improved universal constants

**Verdict: PASS for the stronger proof supplied after the preceding artifact review.** It improves the matching bound to `ν≤√(Rm)≤√2 R^(3/2)` and the adjacency-rank bound to `rank A≤2√(Rm)≤2√2 R^(3/2)`. This is a proof-only acceptance; I made no core edits or external publication. The same elementary `m≤2R²` lemma proved above supplies the final inequalities. Neither new constant is asserted to be optimal.

For any matching M with ν edges, Cauchy–Schwarz gives

    ν² ≤ (Σ_{uv∈M} 1/√(d_ud_v)) (Σ_{uv∈M} √(d_ud_v)).

The first factor is at most R because M is a subset of the edges and weights are positive. By AM–GM, the second factor is at most `½Σ_{uv∈M}(d_u+d_v)`. A matching uses each vertex at most once, so this is at most `½Σ_v d_v=m`. Therefore `ν²≤Rm`. Combining with `m≤2R²` gives the explicit lower bound `R≥2^(−1/3)ν^(2/3)`. In particular the weak matching-number conjecture receives this improved constant; the suggested constant one is still not established.

The rank step needs a genuinely fractional matching, and the proposed proof provides one. Let r=rank(A)>0. Since A is a real symmetric matrix, it has precisely r nonzero real eigenvalues. The coefficient of `x^(n−r)` in its characteristic polynomial is `(−1)^r` times the product of those r nonzero eigenvalues and is nonzero. The principal-minor expansion expresses that same coefficient as `(−1)^r Σ_{|S|=r}det A[S]`. Hence at least one principal r-by-r minor is nonsingular. Symmetry is essential to this reasoning about rank and nonzero eigenvalues; it holds for the ordinary undirected adjacency matrix under review.

For such a principal minor, its determinant expansion has at least one nonzero permutation term. The zero diagonal prevents fixed points. Each remaining cycle has length at least two, and every directed step follows an actual graph edge. Assign each undirected edge e weight z_e equal to half the number of times this permutation traverses e, setting all other weights to zero. A two-cycle traverses its edge twice and gives z_e=1; a longer cycle traverses each of its edges once and gives z_e=1/2. Vertex-disjoint permutation cycles prevent extra multiplicity. Thus `0≤z_e≤1`, each of the r covered vertices has incident weight exactly one, every other vertex has incident weight zero, and `Σ_e z_e=r/2`.

Weighted Cauchy–Schwarz applied to `√(z_e/√(d_ud_v))` and `√(z_e√(d_ud_v))` gives

    (r/2)² ≤ (Σ_e z_e/√(d_ud_v)) (Σ_e z_e√(d_ud_v)).

The first factor is at most R because z_e≤1. For the second factor, AM–GM and the incident-weight bound yield

    Σ_{uv} z_uv√(d_ud_v)
      ≤ ½Σ_{uv} z_uv(d_u+d_v)
      = ½Σ_v d_v (Σ_{e incident to v}z_e)
      ≤ ½Σ_v d_v = m.

All degrees in these expressions are original graph degrees, including for vertices of the principal minor. Every used edge has positive endpoint degrees. Consequently `r²/4≤Rm`, proving the claimed sharper rank inequality. A zero-rank or edgeless graph is handled directly. Isolated vertices in an otherwise nonempty graph do not alter the argument.

No rounding of the fractional matching is permitted or needed: for example, a triangle has rank three, while its largest integral matching has size one. Thus replacing the fractional-cover argument by `rank A≤2ν` would be false. The supplied weighted argument correctly retains the half-weights on odd cycles and avoids that pitfall. Possible cancellation among determinant terms is also harmless: nonzero determinant guarantees existence of at least one nonzero term, which is all the construction uses.

This stronger upper bound leaves the optimal-power conclusion unchanged and lowers the proved universal rank constant from eight to `2√2`. The independently verified nonsingular, perfectly matched family still excludes every smaller exponent. Historical novelty and the best possible multiplicative constants remain outside this mathematical verdict.

## Final bipartite corollary and double-cover audit

**Verdict: PASS, by symbolic review only; no new computation.** For a bipartite graph with at least one edge, adjacency eigenvalues occur in opposite pairs: conjugation by the diagonal matrix that is +1 on one part and −1 on the other sends A to −A. Thus both ρ and −ρ occur, and `2m=tr(A²)≥2ρ²`. Combining `ρ²≤m` with the already proved `m≤Rρ` gives `m≤R²`. The weighted matching and rank lemmas therefore imply

    ν≤R^(3/2),       rank A≤2R^(3/2).

Equivalently `R≥ν^(2/3)` holds on the bipartite class. Its coefficient one is best possible uniformly on that class, since K₂ has ν=R=1. Similarly, the rank upper-bound coefficient two is best possible uniformly on the class, since K₂ has rank two and R=1. This sharp-constant statement includes small graphs; it does not assert asymptotic sharpness. Neither conclusion establishes matching coefficient one for general nonbipartite graphs.

For the lower-exponent obstruction, take the bipartite double cover of a member of the both-matched family. Its vertices are `(v,0),(v,1)`, and each original edge uv lifts to the two edges `(u,0)(v,1)` and `(v,0)(u,1)`. Its adjacency matrix is `[[0,A],[A,0]]`, whose rank is exactly twice rank(A); swapping block rows turns it into `diag(A,A)`. Each copied vertex keeps its original degree, and each original edge contributes two identical Randić weights, so the new R is exactly twice the original R. Nonsingularity follows immediately.

Connectivity also holds here. The base graph is connected and contains a triangle consisting of a matched pair in one part and any vertex in the other part. An odd closed walk lets a lifted walk switch between the two copies of a base vertex. Together with lifted base paths, this makes both copies of every vertex reachable. The base perfect matching lifts to two cross-copy edges per matched pair and therefore covers every copied vertex exactly once. The cover remains finite and simple.

For every fixed p<3/2, the double-cover ratio is

    rank(Â)/R(Ĝ)^p = 2^(1−p) · rank(A)/R(G)^p → +∞.

The prefactor is fixed and positive. Hence exponent 3/2 is necessary even for **connected bipartite graphs with nonsingular adjacency and an explicit perfect matching**, and the preceding bipartite upper bound establishes that it suffices. These are audited mathematical implications of the displayed constructions. They do not assert novelty, settle the general-graph coefficient-one matching question, or establish any larger asymptotic constant.
