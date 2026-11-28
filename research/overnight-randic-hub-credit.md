# Unused internal-edge credit closes the sharp unrestricted Randić coefficient

Written 2026-11-28. **Candidate universal theorem, pending independent exact-artifact review:** for finite simple graphs with maximum fractional matching mass `F->infinity`,

    liminf R/F^(2/3)>=3/2^(1/3).                   (1)

The known matched complete-bipartite family attains this leading coefficient. Thus, subject to independent review, the asymptotic coefficient is sharp. The proof also gives the absolute-error form

    R >= [3/2^(1/3)]F^(2/3)-O(F^(3/5)).            (2)

This is an original-degree argument. It does not transfer the matching number or index of an induced graph. A bipartite auxiliary graph is used only to bound a cross-edge contribution after explicitly paying for all its denominator changes.

## Scope, plan, and inputs

Only this report is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, core edit, commit, publication, contact, or new delegate was used. The plan is to split used and unused internal weights, prove a paid cross-edge comparison, combine it with signed original-degree volume localization, and optimize a scalar certificate. The parent owns independent review and promotion.

Direct context inputs are `overnight-randic-effective-volume.md`, SHA-256 `43a033869b9c10eb0ad81481c261bf2bb591dc4ed8a09115dfee726f7f99296b`, and the earlier original-degree localization and false-transfer reports it cites. The effective-volume bound is not an assumption in the proof below. The same matching Cauchy and elementary spectral estimates are reconstructed here.

The new distinction from the previous local payment attempts is that internal edges of the nonhub side pay for reducing that side's denominators. The retained matching's used part is protected; its absence from the payment ledger costs only `f/sqrt(B)`. No discarded-vertex mean comparison is asserted.

## 1. Paid cross-edge lemma with original degrees

Fix `B>0` and partition the original graph into

    H={u:d_u>B},    N=V\H,    h=|H|.

Let `z` be any feasible fractional matching supported inside `N`, with mass `f>0`, loads `ell_v<=1`, and

    T=sum_{uv in E(N)} z_uv sqrt(d_u d_v).

All degrees in this definition and the following original contributions are original graph degrees. Put

    c=e(H,N),
    U=sum_{uv in E(N)} z_uv/sqrt(d_u d_v),
    V=sum_{uv in E(N)} (1-z_uv)/sqrt(d_u d_v),
    X=sum_{uv in E(H,N)} 1/sqrt(d_u d_v).

Thus `R=U+V+X+R_HH`, and `U>=f^2/T` by weighted Cauchy. In particular, the used matching contribution has not been offered as payment for another term.

For `v in N`, write `c_v=d_H(v)` and `q_v=d_N(v)`, so `d_v=c_v+q_v`. Holding original hub degrees fixed, replace only its cross-edge denominator `sqrt(d_v)` by `sqrt(c_v)` when `c_v>0`. The increase is

    Gamma_v=(sum_{u in N(v) intersect H}1/sqrt(d_u))
                 [1/sqrt(c_v)-1/sqrt(d_v)].

It is zero when `c_v=0`. Since every hub has degree greater than `B`,

    Gamma_v <= (c_v/sqrt(B))[1/sqrt(c_v)-1/sqrt(d_v)]
      = q_v sqrt(c_v)/[sqrt(Bd_v)(sqrt(d_v)+sqrt(c_v))]
      <= q_v/[2sqrt(Bd_v)].                       (3)

For vertices with `c_v=0` and `d_v>0`, the final bound still holds. Isolated vertices contribute zero and are omitted from reciprocal sums.

Every neighbor of a vertex in `N` along an `N`-internal edge has original degree at most `B`. The unused internal contribution consequently satisfies

    V >= (1/2)sum_{v in N, d_v>0}
                     (q_v-ell_v)/sqrt(Bd_v).       (4)

To check the direction, sum the actual unused incident Randić contributions at each endpoint: they are at least `(q_v-ell_v)/sqrt(Bd_v)`. Dividing their total by two gives (4). The expression `q_v-ell_v` is nonnegative because the retained matching is supported inside `N` and has edge coefficients at most one.

Combining (3)-(4), and using `sum ell_v=2f` and `d_v>=1` at every loaded vertex,

    sum_v Gamma_v <= V+epsilon,
    epsilon=(1/2)sum_v ell_v/sqrt(Bd_v)
             <=f/sqrt(B).                         (5)

The identity between the modified and original cross sums therefore gives

    U+V+X >= U+X_tilde-epsilon,                    (6)

where

    X_tilde=sum_{uv in E(H,N)}1/sqrt(d_u c_v),

with `u in H`, `v in N`. Each cross edge is counted once. This is the entire payment ledger; no used coefficient is counted twice.

Assume `delta=h/B<1`. In the actual bipartite cross graph, hub `u` has degree `a_u=d_N(u)=d_u-d_H(u)`. Because `d_H(u)<=h-1<=h` and `d_u>B`,

    a_u/d_u>=1-h/B=1-delta.

For each cross edge, its contribution to `X_tilde` is therefore at least `sqrt(1-delta)` times its ordinary contribution using bipartite degrees `a_u,c_v`. The bipartite cross graph has Randić index at least `sqrt(c)` when `c>0`: its adjacency spectral radius is at most `sqrt(c)`, and weighted Cauchy plus the degree-vector Rayleigh bound gives this index lower bound. For `c=0` the same assertion is zero directly.

Dropping the nonnegative original `R_HH` in (6) now proves the finite lemma

    R >= f^2/T+sqrt(1-delta)sqrt(c)-f/sqrt(B),
    delta=h/B<1.                                  (7)

No claim that deleting all internal edges decreases the original index is used. The rise caused by `N`-internal deletion was explicitly paid by the unused part in (5), and the hub-degree change was bounded separately.

## 2. Supporting the matching on low original degrees

Fix `1<=D<B` and put `L={v:d_v<=D}`, a subset of `N`. From an optimal fractional matching of mass `F`, zero every weight meeting a vertex outside `L`. The removed mass is at most the number of those vertices, so

    f>=F-2m/D.                                    (8)

Suppose this lower bound is positive. AM-GM and endpoint loads give

    T <=(1/2)sum_{v in L}d_v.

Let `t` be the number of edges inside `N` with at least one endpoint in `L`, counting an edge inside `L` once. Then

    sum_{v in L}d_v=e(L,H)+e(L,N\L)+2e(L)
                      <=c+2t.

Each of those `t` edges has one endpoint of degree at most `D` and the other of degree at most `B`. Its original Randić weight is at least `1/sqrt(DB)`. Therefore

    t<=R sqrt(DB),
    T<=c/2+tau,    tau=R sqrt(DB).                 (9)

These estimates involve edge counts and original weights only. In particular, there is no assertion that the matching survives in the auxiliary bipartite cross graph; its retained edges are deliberately inside the nonhub side, and its used contribution remains the first term in (7).

## 3. Quantitative regime with bounded normalized index

Fix `C>=1` and consider graphs satisfying `R<=C F^(2/3)` with large `F`. The elementary inequalities

    F^2<=Rm,    m<=2R^2

give

    C^(-1)F^(4/3)<=m<=2C^2F^(4/3).                (10)

For completeness, the first follows from used-weight Cauchy and `T_full<=m`. For the second, put `S=sum_e sqrt(d_u d_v)`. Rayleigh with vector `sqrt(d_v)` gives `S<=m rho<=m sqrt(2m)`. Cauchy gives `m^2<=RS`, hence `R>=sqrt(m/2)`.

Choose

    D=F^(2/5),   B=F^(4/5).

For sufficiently large `F`, `1<=D<B`, and (8)-(10) yield

    f>=F-4C^2F^(14/15),
    tau<=C F^(19/15),
    delta=h/B<=2m/B^2<=4C^2F^(-4/15),
    f/sqrt(B)<=F^(3/5).                           (11)

The last inequality uses `f<=F`. In particular the credit error is below the leading `F^(2/3)` scale.

It remains to justify that `tau` is small relative to `c`, rather than merely to `m`. Assume explicitly

    F^(1/15)>=8C^2.                               (12)

Then `f>=F/2`. Weighted Cauchy gives `T>=f^2/R>=F^(4/3)/(4C)`, while `tau<=F^(4/3)/(8C)`. Equation (9) consequently forces

    c>=F^(4/3)/(4C)>0,
    tau/c<=4C^2F^(-1/15).

Thus, with `xi=8C^2F^(-1/15)`,

    T<=(c/2)(1+xi).                               (13)

Condition (12) also ensures the upper bound on `delta` is strictly smaller than one. All denominators and square roots used below are therefore valid.

## 4. Scalar minimization gives the sharp coefficient

Substitute (13) into the paid certificate (7):

    R+F^(3/5)
      >=2f^2/[(1+xi)c]+sqrt(1-delta)sqrt(c).

For positive `A,B,f,c`, minimizing `A f^2/c+B sqrt(c)` over `c>0` gives

    A f^2/c+B sqrt(c)
       >=[3/2^(2/3)] A^(1/3) B^(2/3) f^(2/3).

With `A=2/(1+xi)` and `B=sqrt(1-delta)`, this proves the finite bound

    R+F^(3/5)
      >=[3/2^(1/3)] [(1-delta)/(1+xi)]^(1/3) f^(2/3).  (14)

Using only the explicit estimates in (11), one may weaken this to the fully displayed certificate

    R+F^(3/5)
      >=[3/2^(1/3)]
        [(1-4C^2F^(-4/15))/(1+8C^2F^(-1/15))]^(1/3)
        [F-4C^2F^(14/15)]^(2/3),                  (15)

whenever `R<=C F^(2/3)`, `C>=1`, and (12) holds. All replacement directions are monotone in positive factors.

Equation (15) gives

    R >=[3/2^(1/3)]F^(2/3)-O_C(F^(3/5)),           (16)

by fixed-power estimates on compact positive intervals. The largest relative error is `O_C(F^(-1/15))`; multiplying by `F^(2/3)` gives `F^(3/5)`. The matching-mass error, spectral hub error and paid matching credit have all been included. No limiting theorem has been used to infer (15).

For universal quantifiers, fix `C=3`. Graphs with `R>3F^(2/3)` already exceed the claimed leading coefficient. The remaining graphs satisfy (16) with one fixed constant and one fixed threshold. This proves (2), and hence (1), over all sequences with `F->infinity`.

## 5. Sharpness and the role of the previous relaxed optimum

The known single-sided matched complete-bipartite construction suffices. For positive even `t`, take a complete bipartite graph with parts of orders `t^3,t`, and add a perfect matching inside the large part. It has a perfect matching on all vertices, obtained by matching the small-part vertices to the endpoints of `t/2` large-part pairs and keeping the remaining pairs. Hence

    F=(t^3+t)/2.

The original degrees are `t+1` on the large part and `t^3` on the small part, giving

    R=t^3/[2(t+1)]+t sqrt(t^3)/sqrt(t+1)
       =(3/2+o(1))t^2.

Therefore `R/F^(2/3)->(3/2)2^(2/3)=3/2^(1/3)`. This family and construction operation were already credited in the existing source trail; no new construction or priority claim is made here.

The positive optimum `e(H)/m=1-sqrt(3)/2` from the previous threshold relaxation is not assumed impossible. Instead, a different hub threshold and a more precise payment ledger bypass the single global spectral relaxation that produced it. Any internal nonhub edges that could depress the cross contribution supply unused Randić weight paying for that depression. The protected matching component is lost from that ledger only at the vanishing scale in (5). Internal true-hub edges alter the hub denominators by a vanishing relative factor because `B` exceeds `sqrt(m)` in the bounded-ratio regime.

This explains why the argument does not conflict with the earlier generic deletion obstruction: it neither discards an arbitrary peripheral padding set nor supposes discarded cross edges have suitable mean degrees. The paid operation removes edges internal to a degree-bounded side, with the opposite side separated by the same degree threshold. Its exact unpaid amount is explicitly retained.

## Validation and remaining boundaries

Self-review checked: the used/unused ledger and its endpoint factor one-half; the scalar factor at most one-half in (3); vertices with no cross neighbors; isolates; the direction of (4); positivity of `q_v-ell_v`; `sum ell_v=2f`; original versus auxiliary degrees; the hub-relative factor before applying the bipartite lower bound; no matching transfer to the auxiliary graph; negligible retained-mass loss; the precise edge count in (9); a positive lower bound for `c` before relative-error replacement; every exponent in (11)-(16); scalar minimization; universal quantifiers; and the even-parameter sharp family.

Independent exact-source audit is required before promotion. The note does not provide a universal finite coefficient `3/2^(1/3)` with zero error, a best error exponent, a full extremal classification, historical novelty, or external peer review. Numerical/search diagnostic usage remains **0 seconds**, literature queries **0**. Only this research artifact is delivered.
