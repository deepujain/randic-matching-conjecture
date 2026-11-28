# A bounded additive harmonic deficit

Written 2026-11-28, input snapshot 2026-11-28T07:31:22Z. This analytical continuation writes only this note. It proves the finite inequality below and, conservatively,

    H >= sqrt(8F) - 285

for every finite simple graph, where `H=sum_{uv in E}2/(d_u+d_v)` is the ordinary harmonic index and `F` is the maximum fractional matching number. All degrees throughout are original graph degrees. The lead independently reconstructed the main effective-weight argument before this note was saved; independent review of this exact artifact remains pending. No originality, publication priority, external referee approval, or formal verification is claimed.

Inputs: `overnight-harmonic-next.md`, SHA-256 `dbad06a3b22e27bd3a0a3bacdff61bc3244621b5e502450d046e03fc3536e5e0`; `overnight-harmonic-constants.md`, SHA-256 `3f09593fa4e214c126fa6a94c10d264b07eea7df02a35c8ec816187c80c85a95`.

## 1. Previously established elementary bounds

The two input notes prove, for every nonempty graph,

    H >= 1,
    F <= ceil(H)[ceil(H)+1]/2 < (H+1)(H+2)/2,            (1)
    |{v:d_v>3H}| <= 3H.                                (2)

For clarity, (2) follows from the degree-prefix estimate

    H >= k-k(k-1)/(2D),

where `k=ceil(2H)` and `D` is the next degree. If `k<n`, this gives `D<=2H+1<=3H`, and every vertex of degree above `3H` is among the first `k<=3H` vertices. If `k>=n`, there are at most `k<=3H` vertices in total. The prefix estimate, including its boundary cases and proof by endpoint charges, is in the first input.

## 2. Retained mass and an effective number of hubs

Set

    A={v:d_v>3H},   B=V\A,   k=|A|<=3H.

Take an optimal fractional matching `z`, and zero its weights on edges meeting `A`. At most `k` mass is removed, since every removed edge uses at least one unit of its own weight in the summed capacities on `A`. The retained mass `P` therefore satisfies

    P >= F-3H.                                         (3)

Only fractional weights have been removed; the graph and all degrees stay unchanged. Write `ell_v=sum_{e incident to v}z_e` for retained loads, and let `y` be the full original harmonic contribution of all edges in `E(B)`. Thus `0<=ell_v<=1`, `sum_B ell_v=2P`, `0<=y<=H`, and

    e(B) <= 3H y.                                      (4)

Assume `P>0`. Define

    w=sum_{u in A}min{1,d_u/(2P)}.

The reciprocal factor in weighted Cauchy satisfies

    T=(1/2)sum_{v in B}ell_v d_v <= e(B)+Pw.             (5)

Indeed the `B`-neighbor part of the degree sum is at most `e(B)`. For a fixed `u in A`, its contribution is `(1/2)sum_{v in N(u) intersect B}ell_v`, which is at most `(1/2)min{d_u,2P}`. Summing gives `Pw` exactly as an upper bound for the remaining part.

Weighted Cauchy on the retained edges gives

    P^2 <= [sum_{uv in E(B)}z_uv 2/(d_u+d_v)] T
        <= y[e(B)+Pw].

Here `z_uv<=1` justifies replacing the weighted harmonic sum by `y`. Combining with (4) and dividing by `P` yields

    wy >= P-3H y^2/P.                                  (6)

## 3. Harmonic cost of the effective hubs

For `u in A`, at most `k<=3H` of its neighbors are outside `B`. Every neighbor in `B` has degree at most `3H`. The sum of its original harmonic contributions on edges to `B` is consequently at least

    c(d_u)=2(d_u-3H)/(d_u+3H).

Assume also `2P>=3H`. For every real `d>=3H`,

    c(d) >= 2min{1,d/(2P)}-6H/P.                       (7)

To verify (7), on `[3H,2P]` the function `c(d)-d/P` is concave: its second derivative is `-24H/(d+3H)^3`. Its minimum is therefore at an endpoint. At `3H` its value is `-3H/P`; at `2P` its value is `-12H/(2P+3H)>=-6H/P`. For `d>=2P`, monotonicity of `c` gives the same lower bound for `c(d)-2`. The degenerate interval `2P=3H` is covered by these endpoint estimates.

Cross edges from different `u in A` are distinct and disjoint from `E(B)`. Summing (7), using `k<=3H`, proves

    H >= y+2w-epsilon,   epsilon=18H^2/P.              (8)

In particular `H+epsilon>=y+2w>=0`. Squaring, using `(y+2w)^2>=8wy`, and then (6), gives

    (H+epsilon)^2 >= 8P-24H y^2/P
                  >= 8P-24H^3/P.

Since `F<=P+3H`, expansion yields the finite estimate

    8F <= H^2+60H^3/P+324H^4/P^2+24H,                 (9)

valid whenever `P>0` and `2P>=3H`. A bound containing only `F,H` follows for nonempty graphs whenever `F>=9H/2`:

    8F <= H^2+60H^3/(F-3H)+324H^4/(F-3H)^2+24H.      (10)

Indeed (3) then ensures both hypotheses, and replacing positive `P` in the denominators by the smaller positive `F-3H` only increases the right side. No sign of the right side of (6) was assumed.

## 4. An explicit absolute constant

For edgeless graphs `F=H=0`. For nonempty graphs with `H>=sqrt(8F)`, the desired result is immediate. Consider the remaining graphs, so `F>H^2/8`.

If `H>=200`, (3) gives

    P > H^2/8-3H >= (11/100)H^2.

This implies `2P>=3H`. Using (9),

    8F <= H^2+(6000/11+24)H+3240000/121
        < H^2+570H+285^2
        = (H+285)^2.

The numeric comparisons are exact: `6000/11+24=6264/11<570` and `3240000/121<81225=285^2`. Taking nonnegative square roots gives `sqrt(8F)<H+285`.

If `H<200`, (1) gives

    sqrt(8F)<2sqrt((H+1)(H+2))<2H+3,

because `4(H+1)(H+2)<(2H+3)^2`. Thus `sqrt(8F)-H<H+3<203<285`. This completes the universal proof.

The number 285 is a conservative proof constant, with no optimization claim. Together with the known inequality `r<=2F`, it also gives `H>=2sqrt(r)-285` for adjacency rank `r`.

## 5. What remains open

The published join construction already used in the input notes supplies a lower obstruction to any universal additive constant. Take a matched part of size `a=4b^2` and an independent hub part of positive even size `b`, with every cross edge. The graph has a perfect matching, and

    F=2b^2+b/2,
    H=2b^2/(b+1)+8b^3/(4b^2+b+1)
     =4b-5/2+O(1/b),
    sqrt(8F)=4b+1/2+O(1/b).

Hence `sqrt(8F)-H -> 3`. Any constant valid for all finite simple graphs must therefore be at least 3. The candidate bound `H>=sqrt(8F)-3` is not proved here. The construction and its attribution remain prior art; see the cited Bıyıkoğlu source in the input notes.

The effective-weight argument replaces the prior `O(F^(1/4))` error by an absolute error. A focused exact-source audit and independent adversarial review are still required before integration or any priority claim. This note performs neither a fresh literature search nor publication.

## Diagnostic and delivery receipt

The optional deterministic numerical/search pool had a maximum of 30 seconds. Actual numerical/search diagnostic usage: **0 seconds**. No enumeration, random process, seed, solver, or numerical diagnostic command was invoked; seed: none. File reads, hashing, and writing this analytical note are not numerical/search diagnostics.

The checked boundary is the displayed mathematical derivation, including the cases `P=0`, `2P<3H`, small `H`, and edgeless graphs: divisions are used only where their hypotheses were proved, and all remaining cases are handled by (1) or the immediate bound. There are no core edits, external messages, commits, pushes, or publications from this assignment. Exact-artifact independent review remains pending.
