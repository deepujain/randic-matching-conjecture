# Second independent audit: Randić hub-credit proof

Written 2026-11-28. **PASS at the exact source hash below.** I independently reconstructed the unused-credit cancellation, original-degree localization, threshold conditions, scalar optimization, universal quantifiers, and sharp construction. No blocking correction is required.

Reviewed source: `research/overnight-randic-hub-credit.md`, SHA-256

    0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a

Accepted mathematical scope:

    liminf_{F->infinity} R/F^(2/3)>=3/2^(1/3),
    R>=[3/2^(1/3)]F^(2/3)-O(F^(3/5)),

uniformly over finite simple graphs. The displayed matched complete-bipartite sequence attains the leading coefficient. The review also accepts the finite certificate (15) under its stated conditions. It does not accept a zero-error finite inequality, an optimal error exponent, an extremal classification, or a priority claim.

## Scope and method

Only this review is written; the reviewed source is unchanged. Parent assignment explicitly requested this second independent adversarial audit. No numerical processes, searches, literature queries, scripts, core changes, publication, or new delegates were performed. Numerical/search usage **0 seconds**, queries **0**, seed none. The project adapter is absent; no replacement instructions are created.

The proof was checked from the source's definitions rather than from the author's summary. The main adversarial questions were whether used matching weight was counted twice, whether removing nonhub internal degrees was actually paid for, and whether a bipartite auxiliary theorem was being used to transfer a matching or index without a valid comparison. None of those failure modes occurs.

## 1. Exact local ledger

Use the source's original-degree partition `H={u:d_u>B}`, `N=V\H`. For `v in N`, write `c_v=d_H(v)`, `q_v=d_N(v)`, `d_v=c_v+q_v`. For `c_v>0`, direct rationalization gives the denominator increase

    Gamma_v
      <=(c_v/sqrt(B))(1/sqrt(c_v)-1/sqrt(d_v))
      =q_v sqrt(c_v)/[sqrt(Bd_v)(sqrt(d_v)+sqrt(c_v))]
      <=q_v/[2sqrt(Bd_v)].                         (A)

The last direction follows from `d_v>=c_v`, so the scalar ratio is at most one-half. For `c_v=0`, the actual increase is zero and the same upper bound remains valid. Isolates contribute neither loads nor edges and are omitted from reciprocal sums.

Let `z` be the retained fractional matching supported inside `N`, with loads `ell_v` and mass `f`. Its used and unused contributions are `U` and `V`. Every internal neighbor of `v` has original degree at most `B`; hence the unused incident sum at `v` is at least

    (q_v-ell_v)/sqrt(Bd_v).

Every internal edge is counted at its two endpoints, giving precisely

    V>=(1/2)sum_v(q_v-ell_v)/sqrt(Bd_v).            (B)

There is no negative-coefficient issue: `ell_v<=q_v`, since edge coefficients are nonnegative and at most one. Combining (A)-(B),

    sum Gamma_v<=V+(1/2)sum ell_v/sqrt(Bd_v)
               <=V+f/sqrt(B).                    (C)

The last bound uses `sum ell_v=2f` and original `d_v>=1` whenever a load is positive. Thus all of the paid amount is unused weight. The used part remains intact and independently satisfies `U>=f^2/T`. This checks both the factor one-half and the absence of double payment.

## 2. Auxiliary cross graph and hub degrees

After (C), the modified cross sum has weights `1/sqrt(d_u c_v)`, with the hub's original `d_u` still present. In the bipartite cross graph its hub degree is `a_u=d_N(u)`. If `delta=h/B<1`,

    a_u/d_u=1-d_H(u)/d_u>=1-h/B=1-delta.

Hence the modified cross sum is at least `sqrt(1-delta)` times the ordinary bipartite cross index. This is a termwise comparison; no matching is moved to the cross graph.

For a bipartite graph with `c` edges, its spectral radius is the operator norm of the rectangular cross-incidence matrix, at most its Frobenius norm `sqrt(c)`. For any graph with `c>0` edges, Cauchy and the Rayleigh vector `sqrt(degree)` give

    c^2<=R_cross S_cross,
    S_cross=sum_edges sqrt(a_u c_v)<=c rho_cross.

Therefore `R_cross>=c/rho_cross>=sqrt(c)`. The zero-edge case is immediate. Combining this comparison with (C), preserving the used term and dropping only nonnegative `R_HH`, reconstructs source equation (7):

    R>=f^2/T+sqrt(1-delta)sqrt(c)-f/sqrt(B).

The denominator changes on both sides of each cross edge have thus been handled explicitly and separately.

## 3. Retained matching and edge-volume localization

For `L={v:d_v<=D}` with `1<=D<B`, removing every optimal matching coefficient meeting `V\L` loses at most `|V\L|<=2m/D`, so `f>=F-2m/D`. Each remaining coefficient is supported on original low-degree vertices.

AM-GM on each retained edge and the load capacities give `T<=(1/2)sum_{v in L}d_v`. If `t` counts `N`-internal edges touching `L`, once each, then

    sum_{v in L}d_v=e(L,H)+e(L,N\L)+2e(L)<=c+2t.

Each of those `t` edges has original weight at least `1/sqrt(DB)`, so `t<=R sqrt(DB)`. Thus `T<=c/2+tau`, `tau=R sqrt(DB)`, exactly as claimed. Edges inside `L` are correctly counted twice in the degree sum and once in `t`.

The auxiliary cross graph has no role in these matching estimates. In particular, the retained matching lies in `L`, inside the nonhub side, rather than being asserted to survive an induced or bipartite reduction.

## 4. Constants, powers, and positivity threshold

The global inputs reconstruct independently:

    F^2<=Rm,
    m<=2R^2.

For the first, used-weight Cauchy has reciprocal factor at most `(1/2)sum ell_v d_v<=m`. For the second, `S=sum_edges sqrt(d_u d_v)<=m rho<=m sqrt(2m)` and `m^2<=RS` imply `R>=sqrt(m/2)`.

Under `R<=C F^(2/3)`, these yield `m<=2C^2 F^(4/3)`. With `D=F^(2/5)` and `B=F^(4/5)`, the exponents check as follows:

    (4/3)-(2/5)=14/15             for removed mass,
    (2/3)+(1/2)(2/5+4/5)=19/15   for tau,
    (4/3)-2(4/5)=-4/15           for delta,
    1-(1/2)(4/5)=3/5             for paid used credit.

If `F^(1/15)>=8C^2`, then `F>1`, so `1<=D<B`; also

    f>=F/2>0,
    tau<=F^(4/3)/(8C),
    T>=f^2/R>=F^(4/3)/(4C).

The last inequality together with `T<=c/2+tau` forces `c>=F^(4/3)/(4C)>0` before any division by `c`. Consequently `tau/c<=4C^2F^(-1/15)` and `T<=(c/2)(1+xi)`, `xi=8C^2F^(-1/15)`.

The same threshold gives

    delta<=4C^2F^(-4/15)
          <=1/(1024C^6)<1.

Thus the matching mass, cross count, reciprocal factors, square roots, and fractional powers in the finite certificate are all valid. No unspecified asymptotic threshold is used to make its displayed terms meaningful.

## 5. Optimization, error, universal quantifiers, and sharpness

Setting `x=sqrt(c)`, minimization of `Af^2/x^2+Bx` gives `x^3=2Af^2/B` and minimum

    [3/2^(2/3)]A^(1/3)B^(2/3)f^(2/3).

With `A=2/(1+xi)` and `B=sqrt(1-delta)`, this is precisely the coefficient `3/2^(1/3)` and factor `[(1-delta)/(1+xi)]^(1/3)` in source (14). Each weakening in (15) has the correct monotone direction. At the explicit threshold, the normalized matching mass lies in `[1/2,1]`, `xi<=1`, and `delta<=1/1024`; fixed-power estimates are uniform on these compact positive intervals. The largest relative error is `O_C(F^(-1/15))`; multiplying by `F^(2/3)` yields the stated absolute error `O_C(F^(3/5))`, also accounting for the paid credit itself.

Fixing `C=3` is valid because `3>3/2^(1/3)`. Graphs above that normalized ratio already satisfy the desired lower bound; all others share one threshold and one error constant. This establishes the uniform all-sequence assertion.

For the sharp sequence, positive even `t` makes the large part `t^3` even. From `t/2` matching pairs in that part, match their `t` endpoints to the `t` small-part vertices and retain the other large-part pairs. This is a perfect matching on all `t^3+t` vertices. Original degrees are `t+1` and `t^3`, so

    F=(t^3+t)/2,
    R=t^3/[2(t+1)]+t sqrt(t^3)/sqrt(t+1)
      =(3/2+o(1))t^2.

The limiting ratio is therefore `(3/2)2^(2/3)=3/2^(1/3)`, as claimed.

## Disposition and limitations

**PASS**, with no blocking findings and no requested source changes. The local cancellation, thresholds, and universal leading coefficient reconstruct independently. This review does not validate the earlier invalid induced-transfer routes, and the audited proof does not rely on them.

Parent integration and any public claim remain separate from this review. Zero-error finite sharp coefficient, optimal remainder, structural classification, and historical novelty remain outside the proved scope. Numerical/search diagnostic usage remains **0 seconds**, literature queries **0**.
