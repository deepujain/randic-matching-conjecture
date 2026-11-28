# Relative matching credit improves the sharp Randić remainder and gives stability

Written 2026-11-28. Candidate refinements, pending independent exact-artifact review:

> For every finite simple graph with maximum fractional matching mass `F`, as `F->infinity`,
>
>     R >= [3/2^(1/3)]F^(2/3)-O(F^(4/7)).          (1)

The implicit constant can be absolute. This improves the preceding `O(F^(3/5))` error. It does not remove the error term, establish a sharp remainder, or claim literature novelty.

A second result describes necessary structure of every sequence attaining the sharp leading coefficient: almost all optimal fractional matching mass has both endpoint degrees asymptotic to `2^(1/3)F^(1/3)`, and a specified original cross-edge biadjacency matrix is asymptotically rank one in relative Frobenius norm. Precise statements and their limitations are below.

## Scope and fixed input

Only this note is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, core edit, commit, publication, contacts, or delegates were used. The parent coordinates independent review.

The accepted input is `overnight-randic-hub-credit.md`, SHA-256 `0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a`. That hash was rechecked and the source is unchanged. Its paid original-degree ledger is restated where needed; its existing exact-artifact reviews are not used to assume the new relative credit estimate or the new stability conclusions.

The plan is to charge the matching exception relative to its actual used index, choose new thresholds, retain all positivity conditions in a finite certificate, and then analyze equality in that certificate. No induced-index monotonicity or unproved graph reduction is used.

## 1. The matching exception is a relative used-index loss

Fix `1<=D<B`. Use original degrees to define

    L={v:d_v<=D},    H={v:d_v>B},    N=V\H,
    h=|H|,   c=e(H,N),   delta=h/B.

From an optimal fractional matching of mass `F`, zero weights meeting vertices outside `L`. Denote retained weights by `z`, mass by `f`, and loads by `ell_v`; define

    T=sum_e z_e sqrt(d_u d_v),
    U=sum_e z_e/sqrt(d_u d_v).

Only retained support edges inside `L` occur in these two sums. Suppose `f>0` and `delta<1` whenever they are used below.

The accepted paid cross-edge calculation yields

    R>=U+X_tilde-epsilon,
    X_tilde>=sqrt(1-delta) R_B>=sqrt(1-delta)sqrt(c),
    epsilon=(1/2)sum_{v in N,d_v>0}ell_v/sqrt(Bd_v). (2)

Here `R_B` is the ordinary Randić index of the bipartite cross graph, and `X_tilde` uses its nonhub cross degrees but the original hub degrees. The original unused internal weights pay for the nonhub denominator changes. The source's coarser estimate was `epsilon<=f/sqrt(B)`.

There is a better estimate because each retained endpoint has degree at most `D`. Regroup the endpoint sum in (2) by retained matching edges:

    epsilon=sum_{uv} [z_uv/sqrt(d_u d_v)]
                              (sqrt(d_u)+sqrt(d_v))/(2sqrt(B))
       <=sqrt(D/B) U.                             (3)

This is exact for the actual used weights; it does not insert an unproved lower floor on loaded degrees or delete additional matching mass. Put `eta=sqrt(D/B)<1`. Weighted Cauchy gives `U>=f^2/T`, so (2)-(3) imply the stronger finite paid certificate

    R >=(1-eta)f^2/T+sqrt(1-delta)sqrt(c).          (4)

The used contribution is reduced by a small relative amount; there is no separate additive matching-credit error. Vertices with zero cross degree and isolates are covered by the original ledger conventions. No zero original degree lies on a retained edge.

## 2. New thresholds and finite positivity conditions

The accepted counting estimates, all in original degrees, are

    f>=F-2m/D,
    T<=c/2+tau,    tau=R sqrt(DB),
    h<=2m/B.                                      (5)

The second follows by counting original degree volume on `L`: its edges to `H` are at most `c`, while edges from `L` inside `N` number at most `R sqrt(DB)` and can count twice in that degree sum.

Fix `C>=1`, and suppose `R<=C F^(2/3)`. The elementary bounds `F^2<=Rm` and `m<=2R^2` give

    C^(-1)F^(4/3)<=m<=2C^2F^(4/3).                (6)

Choose

    D=F^(3/7),    B=F^(5/7).

For `F>1`, `1<D<B`, and every relevant exponent is explicit:

    2m/D<=4C^2 F^(4/3-3/7)=4C^2F^(19/21),
    tau<=C F^(2/3+(3/7+5/7)/2)=C F^(26/21),
    delta<=2m/B^2<=4C^2F^(4/3-10/7)=4C^2F^(-2/21),
    eta=sqrt(D/B)=F^(-1/7).                       (7)

Assume explicitly

    F^(2/21)>=8C^2.                               (8)

Then `f>=F/2>0`, `delta<=1/2<1`, and `eta<1`. Further,

    T>=f^2/R>=F^(4/3)/(4C),
    tau<=F^(4/3)/(8C).

Thus (5) forces a positive cross-edge scale before any division by `c`:

    c>=F^(4/3)/(4C),
    tau/c<=4C^2F^(-2/21).

With `xi=8C^2F^(-2/21)<=1`, the needed relative factor is therefore

    T<=(c/2)(1+xi).                               (9)

All positivity and scale conditions used by the scalar comparison are now finite consequences of (8), not limiting assumptions.

## 3. Improved explicit certificate and universal remainder

Substitute (9) into (4):

    R>=2(1-eta)f^2/[(1+xi)c]+sqrt(1-delta)sqrt(c).

Minimization of `A f^2/c+B sqrt(c)` over positive `c` gives `3A^(1/3)B^(2/3)f^(2/3)/2^(2/3)`. Hence

    R >= [3/2^(1/3)]
           [(1-eta)(1-delta)/(1+xi)]^(1/3)f^(2/3).

Using only (7)-(8), a fully explicit weaker certificate is

    R >= [3/2^(1/3)]
      {[(1-F^(-1/7))(1-4C^2F^(-2/21))]
                              /[1+8C^2F^(-2/21)]}^(1/3)
      [F-4C^2F^(19/21)]^(2/3),                   (10)

provided `C>=1`, `R<=C F^(2/3)`, and (8). Every factor is positive. In particular, lowering `f`, lowering `1-delta`, and increasing `1+xi` all weaken the lower bound in the required direction.

The mass relative error and the `delta,xi` errors are `O_C(F^(-2/21))`; `eta=F^(-3/21)` is smaller. Fixed-power estimates on compact positive intervals give

    R >= [3/2^(1/3)]F^(2/3)-O_C(F^(2/3-2/21))
      = [3/2^(1/3)]F^(2/3)-O_C(F^(4/7)).          (11)

For universal quantifiers take `C=3`. Graphs with `R>3F^(2/3)` already exceed the target leading term, and all remaining graphs obey (11) with one fixed constant and threshold. This proves candidate (1) with an absolute implicit constant. No statement that all finite graphs satisfy the leading expression without an error is inferred.

## 4. Necessary structure of sequences attaining the sharp coefficient

Consider any sequence with `F->infinity` and

    R/F^(2/3)->K_*=3/2^(1/3).

Use the same threshold partition `D=F^(3/7)`, `B=F^(5/7)` and any original optimal fractional matching, restricted as above. All following limits concern this sequence.

### Cross scale and used mass

Equations (6)-(9) make `c/F^(4/3)` bounded above and bounded away from zero. Equations (4) and (9) imply

    R/F^(2/3)>=(1-o(1))[2/x+sqrt(x)],
    x=c/F^(4/3).

The function `2/x+sqrt(x)` has its unique global minimum at `x=2^(4/3)`, with value `K_*`. Every accumulation point must attain this minimum. Consequently

    c/F^(4/3)->2^(4/3).                            (12)

The stronger form `R>=(1-eta)U+sqrt(1-delta)sqrt(c)`, together with `U>=f^2/T` and (9), then squeezes

    U/F^(2/3)->2^(-1/3),
    T/F^(4/3)->2^(1/3),
    T/c->1/2,    TU/f^2->1.                       (13)

For example, the upper limit of `U/F^(2/3)` is at most `K_*-2^(2/3)=2^(-1/3)`, and its lower limit is at least that value by `T<=c(1+o(1))/2`. The analogous lower bound for `T` follows from `T>=f^2/U`. These conclusions do not assume equality in Cauchy; they derive its asymptotic equality from the sharp ratio.

### Effective cross volume and load saturation

Put `D_L=sum_{v in L}d_v` and `W=sum_{v in L}ell_v d_v`. The original-degree inequalities are

    2T<=W<=D_L<=c+2tau.

Since `tau=o(c)` and `2T~c`,

    D_L~W~c,
    sum_{v in L}(1-ell_v)d_v=o(F^(4/3)),
    W-2T=o(F^(4/3)).                              (14)

Also `D_L-e(L,H)` is at most twice the number of `L,N` edges, hence at most `2tau=o(c)`. Thus `e(L,H)/c->1`: almost all original cross edges of this partition meet `L`. The load statement is a degree-volume conclusion; it does not assert that every low vertex is saturated or exclude isolated vertices.

### Matching endpoint degree concentration

On retained support edges define the probability weights `p_e=z_e/f`, the geometric endpoint degree `a_e=sqrt(d_u d_v)`, and

    mu=T/f~2^(1/3)F^(1/3).

The exact identity

    sum_e p_e [sqrt(a_e/mu)-sqrt(mu/a_e)]^2
          =TU/f^2-1->0                            (15)

follows from (13). Further,

    sum_e p_e (sqrt(d_u)-sqrt(d_v))^2/mu
          =(W-2T)/T->0.                           (16)

The first identity forces `a_e/mu->1` in `p`-probability. The second forces the normalized square-root endpoint difference to vanish in probability. Their combination forces each endpoint degree divided by `mu` to tend to one in probability: their product tends to one and their square-root difference tends to zero. Equivalently, for every fixed positive epsilon, the retained matching mass on edges with either endpoint outside

    [(1-epsilon)2^(1/3)F^(1/3),
     (1+epsilon)2^(1/3)F^(1/3)]

is `o(F)`. The removed matching mass is already `o(F)`, so the same assertion holds for the original chosen optimal fractional matching. The estimates apply to any chosen optimum; no special integral or half-integral support was selected.

### Spectral structure of the original cross edges

In the paid ledger write the original nonhub unused contribution as `V` and the total nonhub cross inflation as `Gamma`. Then

    R=U+X_tilde+(V-Gamma)+R_HH,
    V-Gamma>=-epsilon,
    epsilon<=eta U=o(F^(2/3)).

Together with (12)-(13) and `X_tilde>=sqrt(1-delta)R_B>=sqrt(1-delta)sqrt(c)`, this squeezes

    X_tilde/sqrt(c)->1,    R_B/sqrt(c)->1.          (17)

Let `M` be the zero-one biadjacency matrix of the original `H,N` cross edges, and `sigma_1` its largest singular value. It has squared Frobenius norm `c`, while the elementary bipartite index estimate gives `R_B>=c/sigma_1` and `sigma_1<=sqrt(c)`. Equation (17) therefore implies

    sigma_1^2/c->1.

For unit leading singular vectors `u_1,v_1`, this is precisely

    ||M-sigma_1 u_1 v_1^T||_F^2=c-sigma_1^2=o(c). (18)

This is a necessary rank-one approximation in Frobenius norm. It is not asserted to give a complete-bipartite edit-distance classification, full-graph spectral structure, or an induced-graph index comparison. The auxiliary index entered only through the already paid comparison (2).

## Validation and remaining boundary

Self-review checked the edgewise relative-credit identity (3), strict positivity of `1-eta` and `1-delta`, retained matching mass before division, the positive lower bound on `c`, each exponent in (7), the complete finite certificate (10), the fixed-`C` universal dichotomy, the unique scalar minimum, used-mass and Cauchy saturation, all endpoint normalization factors in (15)-(16), and the distinction between a cross-edge matrix approximation and a structural theorem for the full graph.

The new claims (1), (10), and (12)-(18) require independent exact-source review. No optimal error exponent, zero-error finite sharp inequality, full extremal classification, or historical novelty is claimed. The accepted input source remains unchanged. Numerical/search diagnostic usage **0 seconds**, literature queries **0**. Only this research note is delivered.
