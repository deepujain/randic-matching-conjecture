# Independent adversarial review: sharp harmonic asymptotic coefficient

Date: 28 November 2026 UTC. Role: independent AI mathematical reviewer. This is a mathematical audit, not a literature-priority determination or external human peer review. No numerical search, enumeration, random samples, literature search, core edit, publication, or spawning was performed.

Reviewed source files and exact SHA-256 hashes:

- `research/overnight-harmonic-constants.md`: `3f09593fa4e214c126fa6a94c10d264b07eea7df02a35c8ec816187c80c85a95`
- `research/overnight-harmonic-next.md`: `dbad06a3b22e27bd3a0a3bacdff61bc3244621b5e502450d046e03fc3536e5e0`

## Verdict

**PASS.** I reconstructed the degree-prefix prerequisite, high-degree count, retained fractional-matching argument, original-degree weighted Cauchy estimate, heavy-vertex charging, finite inequality, uniform asymptotic error, sharpness families, and rank implication. No blocking flaw was found.

The argument proves, for every finite simple graph with ordinary harmonic index H and maximum fractional matching mass F,

\[
H\ge 2\sqrt2\sqrt F-O(F^{1/4}),
\]

with an absolute implied constant. In particular the leading coefficient is valid universally. The cited join family attains the coefficient, so it is sharp. A crude fully explicit consequence established below is

\[
\boxed{H\ge2\sqrt2\sqrt F-1024F^{1/4}.}
\]

The constant 1024 is deliberately loose and only certifies uniformity. This is not a useful finite-error optimization. The asymptotic coefficient does not imply the false finite statement H>=2sqrt(2F) without an error term.

## 1. Definitions and prefix prerequisite reconstructed

All graph degrees below are the original degrees. Isolated vertices can be removed without changing H, any feasible matching mass, or adjacency rank. Let z_e>=0 satisfy sum of incident z_e<=1 at each vertex, and let F=sum z_e. Each z_e<=1 follows immediately. The proof works for any such feasible mass, not only a maximum.

For m>=1, every edge uv has d(u)+d(v)-1<=m, so H>=2m/(m+1)>=1. Order nonisolated vertices by decreasing original degree. For a prefix U of size k<n, put D=d_(k+1)>0 and let W be the remaining vertices.

Charge 1/d(u) for every incidence at u in U. The total is k. A cross edge uv, u in U and v in W, has harmonic weight at least 1/d(u). An internal edge uv in U, after ordering d(u)>=d(v), has charge deficit

\[
\frac1{d(u)}+\frac1{d(v)}-\frac2{d(u)+d(v)}
\le\frac1{d(v)}\le\frac1D.
\]

Thus the harmonic mass touching U is at least k-e(U)/D, and hence at least k-k(k-1)/(2D). Retained fractional mass wholly in W is at most e(W)<=D H_W, while mass touching U is at most k. Combining gives

\[
F\le D(H-k)+\frac{k(k+1)}2.
\]

Taking k=ceil(H), handling k>=n by F<=n/2, proves the prerequisite triangular bound. It implies F<=3H² for H>=1, hence H>=sqrt(F/3). Edgeless graphs have F=H=0. Ties in the degree ordering cause no issue, and division by zero never occurs after removal of isolates.

## 2. High-degree count: PASS

Set k=ceil(2H). If k>=n, n<=k<=2H+1<=3H. Otherwise the prefix charging bound and H>=H_U yield

\[
H\ge k-\frac{k(k-1)}{2D},\qquad
D\le\frac{k(k-1)}{2(k-H)}.
\]

The denominator is positive since k-H>=H>=1. The inequalities k<=2H+1 and k-1<=2H give D<=2H+1<=3H. Therefore every vertex of degree strictly greater than 3H lies in the prefix, and there are at most k<=3H such vertices. Strict versus non-strict thresholds are consistent, including integer-degree ties.

This count is independent of matching optimality. It does not assume that the harmonic index is monotone under vertex deletion.

## 3. Three scales and medium-degree volume: PASS

For H>=36, let

\[
B=\{d\le3H\},\quad M=\{3H<d\le H^{3/2}\},\quad
A=\{d>H^{3/2}\},\quad h=|A|.
\]

The thresholds are ordered, and |A|+|M|<=3H. Zeroing matching weights on edges incident to A union M loses at most |A|+|M| mass: the sum of those vertex loads counts every removed edge at least once. When F>3H the retained mass P satisfies P>=F-3H>0.

The original harmonic mass H_B of edges inside B obeys e(B)<=3H H_B<=3H², because each such edge has weight at least 1/(3H). If ell_v is the retained fractional vertex load, then 0<=ell_v<=1 and sum_B ell_v=2P. Consequently

\[
T_B=\sum_{uv\in E(B)}z_{uv}\frac{d(u)+d(v)}2
=\frac12\sum_{v\in B}\ell_v d(v)
\le hP+3H^2+\frac32H^{5/2}.
\]

The three terms check independently:

- Neighbors inside B contribute at most (1/2)sum_B d_B(v)=e(B).
- Neighbors in M contribute at most (1/2)e(B,M), which is at most half of the entire degree volume of M. The latter is at most |M|H^(3/2)<=3H^(5/2).
- Each vertex in B has at most h neighbors in A, using graph simplicity. The contribution is at most (h/2)sum ell_v=hP.

There is no assumption that M has small cardinality compared to F without accounting for the lost 3H mass. The large medium-degree volume is retained explicitly in K=3H²+(3/2)H^(5/2).

## 4. Weighted Cauchy and inequality direction: PASS

Write w_uv=2/(d(u)+d(v)). Weighted Cauchy gives

\[
P^2\le
\left(\sum_{E(B)}z_e w_e\right)
\left(\sum_{E(B)}z_e/w_e\right)
\le H_B T_B\le H_B(hP+K).
\]

The middle inequality uses z_e<=1, not equality of the retained support with E(B). The reciprocal factor is exactly the T_B above. This verifies all factors of two using original degrees.

Dividing by P>0,

\[
hH_B\ge P-H_BK/P\ge P-HK/P.
\]

The function x-HK/x is increasing for x>0. Substituting P>=F-3H therefore gives

\[
hH_B\ge F-3H-\frac{HK}{F-3H}.
\]

The lower bound may be negative, but its direction is correct. Neither positivity of that lower bound nor h>0 was assumed.

## 5. Heavy-vertex charging and finite inequality: PASS

Each u in A has at most 3H neighbors outside B, hence at least d(u)-3H neighbors in B. This is positive since d(u)>H^(3/2)>=6H. Their total harmonic contribution is at least

\[
\frac{2(d(u)-3H)}{d(u)+3H}
=2-\frac{12H}{d(u)+3H}
\ge2-\frac{12}{\sqrt H}=:a_H.
\]

Every A-to-B edge is counted once when summing over u in A. Those edges are disjoint from E(B). The remaining edges have nonnegative weights, so H>=a_H h+H_B. Since H>=36, a_H>=0. Thus

\[
H^2\ge(a_Hh+H_B)^2\ge4a_HhH_B.
\]

Combining proves precisely the source's finite inequality

\[
\boxed{H^2\ge4\left(2-\frac{12}{\sqrt H}\right)
\left[F-3H-\frac{H(3H^2+(3/2)H^{5/2})}{F-3H}\right]}
\]

whenever H>=36 and F>3H. At H=36 the outer factor is zero, so the conclusion remains valid. A negative bracket is harmless because the outer factor is nonnegative. The source correctly restricts the finite statement to its denominator and sign conditions.

## 6. Uniform big-O certified with explicit constants

The source's subsequence reasoning is valid, but the following all-graph split removes any possible ambiguity about uniformity.

If H>=3sqrt(F), then H>=2sqrt(2)sqrt(F) already. Suppose instead H<3sqrt(F) and F>=4096. The coarse bound H>=sqrt(F/3) ensures H>=36. Also

\[
F-3H\ge F-9\sqrt F\ge F/2>0.
\]

Since H>=36,

\[
K=3H^2+\frac32H^{5/2}\le2H^{5/2}.
\]

Set E=3H+HK/(F-3H). Using H<3sqrt(F), F>=1, and 3^(7/2)<54,

\[
E\le9\sqrt F+\frac{4H^{7/2}}F
\le225F^{3/4}.
\]

Also H>=sqrt(F/3) gives

\[
48F/\sqrt H\le48\,3^{1/4}F^{3/4}<96F^{3/4}.
\]

Expanding the finite bound, and using E>=0,

\[
H^2\ge(8-48/\sqrt H)(F-E)
\ge8F-48F/\sqrt H-8E
\ge8F-2048F^{3/4}.
\]

Factoring the difference of squares, with no need for the last right side to be positive,

\[
2\sqrt2\sqrt F-H
=\frac{8F-H^2}{2\sqrt2\sqrt F+H}
\le1024F^{1/4}.
\]

For 0<F<4096, F^(1/4)<8, so 2sqrt(2)sqrt(F)-1024F^(1/4)<0; H>=0 suffices. For F=0 the bound is immediate. This proves the explicit universal remainder stated above. All comparisons are symbolic and use deliberately coarse constants; no numerical experiment was run.

In particular the source's H²>=8F-O(F^(3/4)) and H>=2sqrt(2)sqrt(F)-O(F^(1/4)) follow with absolute constants. The coarse prefix theorem establishes the scale; the proof never assumes its desired sharp coefficient.

## 7. Matching-family sharpness: PASS

Take a=4b² with positive even b, a matched a-vertex class, an independent b-vertex class, and all cross edges. A perfect matching exists: select b/2 of the a-side's matched pairs, match their b endpoints to the b hubs, and keep every other internal matching edge. Thus F=(a+b)/2 exactly by the vertex-capacity upper bound.

The a-side degrees are b+1 and hub degrees are a. Counting original edge types gives

\[
H=\frac{a}{2(b+1)}+\frac{2ab}{a+b+1}=4b+O(1),\qquad
F=2b^2+b/2.
\]

It follows that H/sqrt(F) tends to 2sqrt(2). The graph is connected. This checks the mathematical sharpness witness independently; its published prior attribution is unchanged.

## 8. Rank implication reconstructed: PASS

For completeness the classical bridge can be reconstructed directly. A real symmetric adjacency matrix of rank r has a nonsingular principal minor of order r: the corresponding coefficient of its characteristic polynomial is the nonzero product of the r nonzero eigenvalues and equals the sum of principal minors of that order, up to sign. A nonzero determinant term of such a principal submatrix is a permutation whose cycles follow graph edges. There are no fixed points because the diagonal is zero. Assign mass one to each two-cycle edge and mass one-half around every longer cycle. Every covered vertex has fractional load one and the total feasible mass is r/2.

Applying the proved bound to this feasible mass gives

\[
H\ge2\sqrt r-O(r^{1/4}),
\]

hence liminf H/sqrt(r)>=2 as r tends to infinity and equivalently limsup r/H²<=1/4 in that limiting sense. No maximum-matching substitution or reversal of the rank bridge is involved.

For sharpness add perfect matchings inside both classes of K_(a,b), with a=4b² and b positive even. On each class's zero-sum subspace, the adjacency action is its matching permutation, whose eigenvalues are +/-1. On classwise constant vectors the action has matrix [[1,b],[a,1]], with determinant 1-ab!=0. Thus the full graph is nonsingular and r=a+b. Direct edge counting gives

\[
H=\frac{a}{2(b+1)}+\frac{b}{2(a+1)}+
\frac{2ab}{a+b+2}=4b+O(1),
\]

so H/sqrt(r) tends to 2. This proves the asserted rank coefficient sharpness. The construction pattern and the rank-to-fractional-matching bridge remain classical inputs, not novelty claims from this review.

## Disposition

The mathematical promotion gate is satisfied for the exact inspected source: finite inequality under its stated conditions, universal sharp leading coefficient with an absolute O(F^(1/4)) remainder, matching-family sharpness, and rank consequence. No correction is required. A useful optional editorial addition is an explicit remainder bound or a short uniformity paragraph, but the existing proof is already sufficient.

Literature priority, human expert review, publication suitability, and any claim of formal verification remain separate. This report supplies none of those certifications.
