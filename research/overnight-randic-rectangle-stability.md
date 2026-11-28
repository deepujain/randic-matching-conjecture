# From spectral rank-one concentration to one complete bipartite rectangle

Written 2026-11-28. This symbolic note proves a candidate finite matrix lemma, pending independent exact-artifact audit:

> Let `M` be any nonzero finite zero-one matrix, let `c` be its number of ones, and let `sigma_1` be its largest singular value. Put `g=c-sigma_1^2`. There are nonempty row and column sets `I,J` such that
>
>     ||M-1_I 1_J^T||_F^2
>       <=4g-2g^2/c<=4g.                           (1)

The left side is the symmetric-difference count between the edge set of `M` and the single complete bipartite graph `I x J`. No degree uniformity, dimension bound, density lower bound, connectedness, or absence of zero rows/columns is required. The column set `J` can be chosen as the neighborhood of an actual nonzero row.

Consequently, the accepted sharp-Randić condition `c-sigma_1^2=o(c)` does imply proximity to one complete bipartite graph in `o(c)` symmetric-difference edge count, when both edge additions and removals are allowed. This is a theorem about the specified cross-edge matrix, not a classification of the entire original graph.

## Scope, plan, and fixed input

Only this research note is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical algorithm was executed, and no scripts, core edits, publication, commits, queries, or new delegates were performed. The parent owns independent audit and promotion. The project adapter is absent; no replacement instructions are created.

The plan is to project all rows onto one actual row neighborhood, average the projection residual over degree-weighted pivots, and round the resulting multiples at one-half. The finite lemma is proved independently of the graph-theoretic input.

The directly checked accepted input is `research/overnight-randic-sharp-stability.md`, SHA-256 `64fe0173a8e7e8ee8d1ac1e1b79f32c0f8c7fe735e16924a1ce475f04cd235bd`. Its independent review `overnight-randic-sharp-stability-review.md` has SHA-256 `a0fb67091d546adc838194069fd96777989a0ecc8ce6851015d9aa72dbcc243b`. The source hash was rechecked unchanged before applying its spectral conclusion. No historical novelty or optimality of the factor 4 is claimed.

## 1. Row projection and an exact degree-weighted average

Write `x_i` for row `i`, regarded as a vector. Let

    d_i=||x_i||_2^2=number of ones in row i,
    k_ir=<x_i,x_r>=number of common one-columns.

Only rows `r` with `d_r>0` are used as pivots. For a pivot `r`, put `J=N(r)` and `j=d_r=|J|`. The orthogonal projection of row `i` onto the span of `1_J=x_r` is

    (k_ir/j)1_J.

The squared projection residual is

    e_ir=d_i-k_ir^2/j>=0.

Let `E_r=sum_i e_ir` be the total projection residual. Average over pivots using the probability weights `d_r/c`. Then

    sum_{r:d_r>0}(d_r/c)E_r
       =c-(1/c)sum_{i,r}k_ir^2
       =c-||MM^T||_F^2/c
       =c-(sum_l sigma_l^4)/c.                    (2)

Zero rows contribute zero to the omitted intersection terms, so the second sum can include all rows. The singular-value identity is exact for every finite rectangular matrix.

In particular some nonzero pivot satisfies

    E_r<=c-(sum_l sigma_l^4)/c
       <=c-sigma_1^4/c
       =2g-g^2/c.                                 (3)

Since `M` is nonzero, `c>0`, `sigma_1>0`, and `0<=g<c`; every expression and pivot probability is well-defined. This step is the only place the spectral hypothesis enters.

## 2. Rounding projected rows to zero or the pivot neighborhood

Fix the pivot from (3), with neighborhood `J` and size `j`. Put

    I={i:k_ir/j>=1/2}.

It is nonempty because the pivot row itself has ratio one. Define the binary rectangle matrix `Q=1_I 1_J^T`. We show row by row that

    ||x_i-Q_i||_2^2<=2e_ir.                        (4)

Write `d=d_i`, `k=k_ir` and `t=k/j`, noting `0<=k<=min(d,j)`.

If `t<1/2`, rounding chooses the zero row, whose edit count is `d`. Since `k^2/j=tk<=d/2`,

    e_ir=d-k^2/j>=d/2.

If `t>=1/2`, rounding chooses `1_J`. Its edit count is

    d+j-2k=(d-k)+(j-k).

But the projection residual is

    e_ir=(d-k)+t(j-k)
         >=[(d-k)+(j-k)]/2.

All terms here are nonnegative. At equality `t=1/2`, either rounding convention has the same edit count. This proves (4) in every row, including zero rows.

Summing (4) and using (3) gives

    ||M-Q||_F^2<=2E_r<=4g-2g^2/c<=4g,

which proves (1). Because both matrices are zero-one, every unequal entry contributes exactly one to this squared norm; it is precisely the edge symmetric difference, not a weighted surrogate.

For `g=0`, the same argument shows that the original matrix is itself one complete rectangle, possibly with zero rows and columns outside it. For `c=0`, excluded only to avoid division, the empty rectangle represents the matrix exactly.

The proof also gives a finite deterministic construction: compute each row's total projection residual from pairwise neighborhood intersections, choose a nonzero row with residual no larger than their degree-weighted average, and retain the rows whose intersection with its neighborhood occupies at least half that neighborhood. No execution or runtime claim is made here.

## 3. Application to sharp Randić sequences

In the accepted sharp-stability source, consider any sequence with `F->infinity` and

    R/F^(2/3)->3/2^(1/3).

Use its original-degree threshold partition

    H={u:d_u>F^(5/7)},    N=V\H,

and let `M` be the zero-one biadjacency matrix of the original `H,N` cross edges. The accepted conclusions are

    c=e(H,N)~2^(4/3)F^(4/3),
    c-sigma_1^2=o(c).

Applying (1) gives sets `I subset H`, `J subset N` with

    |E(H,N) symmetric-difference (I x J)|=o(c)
       =o(F^(4/3)).                               (5)

This includes both deleting existing cross edges outside the rectangle and adding missing cross edges inside it. Their two counts are individually `o(c)`. It also implies `|I||J|=c+o(c)`, since the difference in the numbers of ones is at most the symmetric-difference count.

The source additionally proves `e(L,H)/c->1` for `L={v:d_v<=F^(3/7)}`. If desired, the column side of the asymptotic rectangle can be confined to `L` without changing (5). Indeed, for the rectangle just found, write `J_bad=J\L`. Then

    |I||J_bad|
       <= e(H,N\L)+|(I x J)\E(H,N)|=o(c).

Replacing `J` by `J intersect L` changes only `o(c)` rectangle entries. The triangle inequality for symmetric difference preserves (5), and its size remains asymptotic to `c`, so it is nonempty eventually. This refinement uses the additional accepted cross-volume conclusion; the finite matrix lemma itself requires none of it.

## Validation and exact scope

Self-review checked the nonzero pivot requirement, degree-weighted average normalization, the fourth-power singular-value identity, the direction of every residual inequality, both rounding cases and ties, zero rows/columns, equality at `g=0`, the interpretation as an unweighted edit count, the product-size consequence, and the optional restriction to `L`.

The conclusion is a necessary cross-edge structure theorem. It does not assert edit-distance proximity of the whole graph to a matched complete bipartite construction, determine `|I|` and `|J|` separately, control edges internal to `H` or `N`, preserve fractional matching under the hypothetical edits, compare indices after editing, or classify all sharp sequences. No such claim is needed for (5).

The finite matrix lemma and its cross-edge application require independent exact-artifact audit before promotion. No shared core or public artifact is changed. Numerical/search diagnostic usage remains **0 seconds**, literature queries **0**.
