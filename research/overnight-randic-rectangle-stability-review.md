# Independent audit of the rectangle stability lemma

Written 2026-11-28. **Verdict: PASS** for the exact finite bound, its constructive row-neighborhood choice, and the stated cross-edge application. I found no mathematical gap. This is an independent symbolic audit, not formal verification, external human peer review, or a literature-priority assessment.

## Exact sources and scope

Audited source: `overnight-randic-rectangle-stability.md`, SHA-256

`dcbbd6548eb74870721965f505653522caee5bbcbcac1179d7bf5de7d331e359`.

The source hash was checked directly. Its graph-theoretic input `overnight-randic-sharp-stability.md`, SHA-256 `64fe0173a8e7e8ee8d1ac1e1b79f32c0f8c7fe735e16924a1ce475f04cd235bd`, and that input's independent review, SHA-256 `a0fb67091d546adc838194069fd96777989a0ecc8ce6851015d9aa72dbcc243b`, were also hash-checked. I reconstructed the finite matrix argument independently rather than treating the existing Randić result as evidence for the new rounding lemma.

The exact claim is: if a nonzero finite zero-one matrix has `c` ones, largest singular value `sigma_1`, and `g=c-sigma_1^2`, then there exist nonempty row and column sets `I,J` with

    ||M-1_I 1_J^T||_F^2<=4g-2g^2/c<=4g.

Only this review file is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, enumeration, source edit, core change, publication, contacts, or further delegation was used.

## 1. Independent reconstruction of the pivot average

Let row `i` be `x_i`, with `d_i=||x_i||^2`, and put `k_ir=<x_i,x_r>`. For every nonzero pivot row `r`, the projection coefficient of row `i` onto it is `k_ir/d_r`. The squared residual is exactly

    e_ir=d_i-k_ir^2/d_r.

This is nonnegative by Cauchy, including when row `i` is zero. Summing over all rows gives `E_r=c-sum_i k_ir^2/d_r`. The weights `d_r/c` on nonzero rows sum to one. Thus

    sum_r(d_r/c)E_r
       =c-(1/c)sum_{i,r}k_ir^2
       =c-||MM^T||_F^2/c
       =c-(sum_l sigma_l^4)/c.

Zero rows have every `k_ir=0`, so extending the intersection sum to all pivots introduces no undefined expression. The singular-value identity is valid for rectangular matrices of any finite dimensions and includes any zero singular values.

At least one nonzero pivot has residual no larger than this average. Since `sum sigma_l^4>=sigma_1^4`, its residual satisfies

    E_r<=c-sigma_1^4/c=2g-g^2/c.

The inequality direction is correct: dropping all but the largest fourth power makes this upper bound larger. Nonzero `M` implies `c>0`, `0<sigma_1^2<=c`, and hence `0<=g<c`; every division and probability is valid. No degree-uniformity or matrix-density hypothesis entered.

## 2. Rounding and the factor two

Fix that pivot, put `J=N(r)` and `j=d_r>0`, and let `k=|N(i) intersect J|`, `d=d_i`, `t=k/j`. We have `0<=k<=min(d,j)`. The source rounds row `i` to zero when `t<1/2`, and to `1_J` otherwise.

In the first case the actual edit count is `d`. Because `k^2/j=tk<=d/2`, the projection residual is at least `d/2`, proving edit count at most twice residual.

In the second case the edit count is exactly `d+j-2k=(d-k)+(j-k)`. The exact residual identity is

    e_ir=(d-k)+t(j-k).

Its right side is at least half the edit count, since `t>=1/2` and both parenthesized quantities are nonnegative. This proof includes ties: at `t=1/2` either rounded value has the same edit count. Zero rows have `t=0` and zero residual and are rounded to zero. The pivot itself has `t=1` and is retained, so `I` and `J` are both nonempty.

Summing the row inequalities gives

    ||M-1_I1_J^T||_F^2<=2E_r<=4g-2g^2/c.

The second advertised bound follows from `g^2/c>=0`. Because both compared matrices are zero-one, the squared Frobenius norm counts precisely unequal entries; no weighting, degree normalization, or extra factor two from a full symmetric adjacency matrix is present. The matrix in the application is a biadjacency block, so each cross edge is represented once.

At `g=0`, all the residuals used by the chosen pivot vanish and rounding gives the original matrix exactly. This correctly recovers one nonempty complete rectangle, allowing zero rows and columns outside it. The zero matrix is excluded from the displayed formula only because of division by `c`; its separate empty-rectangle convention does not affect the nonzero theorem.

The stated deterministic construction is also justified: finite row intersections determine every residual, an eligible pivot exists by averaging, and rounding its row intersections determines the output. The source makes no runtime or executed-computation claim.

## 3. Sharp-Randić application and its precise scope

The accepted input supplies, on a sharp sequence, the original-degree partition `H={d>F^(5/7)}`, `N=V\H`, and its cross biadjacency matrix `M`, with

    c=e(H,N)~2^(4/3)F^(4/3),
    g=c-sigma_1^2=o(c).

The finite result gives a single complete bipartite rectangle differing from these original cross edges in at most `4g=o(c)` entries. Each of the addition and removal counts is separately at most their sum, hence separately `o(c)`. Also the difference of total entry counts is at most symmetric difference, proving `|I||J|=c+o(c)`. The result does not require a bound on matrix dimensions, degrees, or the number of original vertices beyond the finite hypotheses.

The optional restriction to `L={d<=F^(3/7)}` is valid. For `J_bad=J\L`, rectangle entries in `I x J_bad` split into original edges and missing original edges. Their number is bounded by

    e(H,N\L)+|(I x J)\E(H,N)|=o(c).

Deleting those rectangle columns therefore changes `o(c)` entries, and symmetric-difference triangle inequality preserves the `o(c)` comparison to the original cross graph. Since the rectangle size was `c+o(c)`, its restricted size remains `c+o(c)>0` eventually; nonemptiness is not merely presumed. This refinement uses the accepted additional cross-volume conclusion, separately from the matrix lemma.

The conclusion concerns only the cross-edge block. It neither changes the original graph nor compares its Randić index or fractional matching number after edits. It gives no bounds for internal edges, no separate asymptotic side sizes, and no sufficiency or full-family classification of sharpness. These exclusions are consistent with all displayed deductions.

## Disposition

No blocking correction is requested. The finite coefficient `4g-2g^2/c`, row-projection average, rounding factor, nonempty actual-row-neighborhood choice, and cross-only asymptotic application all pass independent reconstruction at the exact source hash. Optimality of the factor four, historical novelty, human peer review, and whole-graph structural classification remain outside this verdict.

The accepted input artifacts were not changed. Only this audit is delivered; numerical/search diagnostic usage **0 seconds**, literature queries **0**.
