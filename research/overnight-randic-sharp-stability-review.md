# Independent audit: relative Randić credit and sharp-sequence stability

Written 2026-11-28. **PASS at the exact source hash below**, separately for the improved remainder and each stated necessity conclusion. No blocking correction is required.

Reviewed source:

    research/overnight-randic-sharp-stability.md
    SHA-256 64fe0173a8e7e8ee8d1ac1e1b79f32c0f8c7fe735e16924a1ce475f04cd235bd

Accepted input checked against the new argument:

    research/overnight-randic-hub-credit.md
    SHA-256 0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a

## Scope and individual dispositions

Only this review is written. The reviewed source and shared core are unchanged. No numerical processes, searches, literature queries, scripts, compilation, publication, or new delegates were performed. Numerical/search usage **0 seconds**, queries **0**, seed none. The parent owns integration and any public claims. The configured project adapter is absent; no replacement instructions are created.

The following scopes pass individually:

- The relative used-index exception estimate, source (3), and paid certificate (4).
- The finite certificate (10), including its explicit positivity threshold.
- The absolute uniform remainder `O(F^(4/7))` with the same sharp leading coefficient `3/2^(1/3)`.
- Cross-edge scale and the used matching/Cauchy limits (12)-(13).
- Degree-volume load saturation and concentration of cross edges on `L`, source (14) and its following statement.
- Endpoint degree concentration for every chosen optimal fractional matching, through exact identities (15)-(16) and the `o(F)` removed mass.
- The cross-index squeeze (17) and relative Frobenius rank-one approximation (18) for the specified original cross-edge matrix.

These are necessary conditions along sequences attaining the sharp leading coefficient. They are not sufficient conditions, a full extremal classification, a complete-bipartite edit-distance theorem, or a zero-error finite inequality.

## 1. Improved credit and remainder

The accepted ledger uses original-degree thresholds `L={d<=D}`, `H={d>B}`, `N=V\H`, and retained matching coefficients `z` inside `L`. Its exception is

    epsilon=(1/(2sqrt(B)))sum_v ell_v/sqrt(d_v).

Regrouping by retained edges gives exactly

    epsilon=sum_{uv} z_uv/sqrt(d_u d_v)
                    *(sqrt(d_u)+sqrt(d_v))/(2sqrt(B)).

Both endpoint degrees on each retained edge are at most `D`, so `epsilon<=eta U`, `eta=sqrt(D/B)<1`. The used contribution is thereby reduced once, by a relative amount. Combining `R>=U+X_tilde-epsilon` with `U>=f^2/T` and the already paid cross comparison yields

    R>=(1-eta)f^2/T+sqrt(1-delta)sqrt(c).

No used coefficient is double-counted, no extra matching mass is discarded at this step, and no matching or index is transferred from an induced graph.

With `D=F^(3/7)`, `B=F^(5/7)`, the exponents reconstruct directly:

    4/3-3/7=19/21,
    2/3+(3/7+5/7)/2=26/21,
    4/3-10/7=-2/21,
    (3/7-5/7)/2=-1/7.

Under `R<=C F^(2/3)`, `C>=1`, and `F^(2/21)>=8C^2`, the accepted global edge-volume bound gives

    f>=F/2>0,
    delta<=1/2<1,
    tau<=F^(4/3)/(8C),
    T>=f^2/R>=F^(4/3)/(4C).

Therefore `c>=F^(4/3)/(4C)>0` before any division by `c`. Also `eta<1`, `xi=8C^2F^(-2/21)<=1`, and `T<=c(1+xi)/2`. All factors in the explicit certificate (10) are positive. Its weakened matching mass and hub factor have the correct directions.

The scalar minimum of `Af^2/c+B sqrt(c)` is `3A^(1/3)B^(2/3)f^(2/3)/2^(2/3)`, preserving the coefficient `3/2^(1/3)`. The largest relative losses are `O_C(F^(-2/21))`; multiplication by `F^(2/3)` gives `F^(12/21)=F^(4/7)`. The relative credit `eta=F^(-3/21)` is smaller and is included. Fixed-power estimates are uniform because the normalized factors remain in compact positive intervals under the explicit threshold.

Taking fixed `C=3` produces an absolute constant and one threshold for the bounded-ratio class; graphs outside that class exceed the desired leading coefficient already. Thus both the finite certificate and the improved universal asymptotic error pass independently of the stability claims below.

## 2. Sharp-sequence scalar and Cauchy stability

Assume `F->infinity` and `R/F^(2/3)->K_*=3/2^(1/3)`, with any chosen original optimal matching. The bounds on `m`, the positive lower bound on `c`, and `c<=m` make `x=c/F^(4/3)` bounded above and bounded away from zero. The lower certificate becomes

    R/F^(2/3)>=(1-o(1))(2/x+sqrt(x)).

The scalar function diverges at both endpoints of the positive line and has its unique minimum at `x=2^(4/3)`, of value `K_*`. Compact subsequence extraction therefore gives the full limit

    c/F^(4/3)->2^(4/3).

The stronger ledger `R>=(1-eta)U+sqrt(1-delta)sqrt(c)` bounds the upper limit of `U/F^(2/3)` by `K_*-2^(2/3)=2^(-1/3)`. Cauchy and `T<=c(1+o(1))/2` give the matching lower limit. Then `T>=f^2/U` and its upper bound squeeze

    U/F^(2/3)->2^(-1/3),
    T/F^(4/3)->2^(1/3),
    T/c->1/2,    TU/f^2->1.

All statements in source (12)-(13) follow. They do not require assuming equality in Cauchy in advance.

## 3. Load-volume stability

For `D_L=sum_{v in L}d_v` and `W=sum_{v in L}ell_v d_v`, the finite inequalities are

    2T<=W<=D_L<=c+2tau.

Because `2T~c` and `tau=o(c)`, both middle expressions are asymptotic to `c`. This gives `D_L-W=o(F^(4/3))` and `W-2T=o(F^(4/3))`, establishing source (14).

Also `D_L-e(L,H)<=2tau=o(c)`, so `e(L,H)/c->1`. The degree-volume qualification is essential and is correctly preserved: the proof does not assert that every low-degree vertex has load near one or rule out isolates.

## 4. Exact endpoint-concentration identities

Let `p_e=z_e/f`, `a_e=sqrt(d_u d_v)`, and `mu=T/f`. Then `sum p_e a_e=mu` and `sum p_e/a_e=U/f`. Direct expansion gives

    sum p_e[sqrt(a_e/mu)-sqrt(mu/a_e)]^2
      =sum p_e(a_e/mu+mu/a_e-2)
      =TU/f^2-1.

Thus source (15), including its normalization and subtractive constant, is exact. Its nonnegative integrand is bounded away from zero outside every fixed neighborhood of `a_e/mu=1`, so `a_e/mu->1` in `p`-probability.

Similarly, `W=sum_e z_e(d_u+d_v)` and `f mu=T` give exactly

    sum p_e(sqrt(d_u)-sqrt(d_v))^2/mu
      =(W-2T)/T,

which verifies (16). Define `X=d_u/mu`, `Y=d_v/mu` on a random retained edge. Then `XY->1` in probability and `(sqrt(X)-sqrt(Y))^2->0` in probability. Their sum satisfies `X+Y=(sqrt(X)-sqrt(Y))^2+2sqrt(XY)->2`, forcing both `X` and `Y` to one in probability.

As `mu~2^(1/3)F^(1/3)`, this is precisely the stated endpoint interval conclusion for every fixed positive epsilon. The discarded mass is at most `4C^2F^(19/21)=o(F)`, so extending the exceptional mass back to the original optimal matching is valid. The proof is uniform over the choice of optimum and does not assume integral or half-integral support. This scope passes.

## 5. Cross-edge spectral stability

The identity `X_tilde=X+Gamma` makes the ledger

    R=U+X_tilde+(V-Gamma)+R_HH

exact. Its potentially negative term obeys `V-Gamma>=-epsilon`, while `epsilon<=eta U=o(F^(2/3))` and `R_HH>=0`. Therefore

    X_tilde<=R-U+epsilon.

The scalar limits make this upper bound asymptotic to `sqrt(c)`. The paid lower comparison gives `X_tilde>=sqrt(1-delta)R_B>=sqrt(1-delta)sqrt(c)`. This proves both limits in source (17) by squeezing.

For the actual zero-one cross biadjacency matrix `M`, its squared Frobenius norm is `c`, its top singular value satisfies `sigma_1<=sqrt(c)`, and the bipartite index bound is `R_B>=c/sigma_1`. Thus `R_B/sqrt(c)->1` forces `sigma_1^2/c->1`. For paired unit leading singular vectors, the best rank-one approximation has squared residual

    ||M-sigma_1 u_1 v_1^T||_F^2=c-sigma_1^2=o(c).

Source (18) therefore passes exactly in its stated relative Frobenius scope. It is not a conclusion about all adjacency edges or a discrete complete-bipartite edit distance. The source explicitly avoids those stronger claims.

## Disposition

**PASS for every separately listed scope.** No blocking source changes are requested. The improved remainder, finite positivity certificate, scalar scales, weighted endpoint-degree concentration for any optimum, degree-volume saturation, and cross-matrix rank-one necessity all reconstruct independently.

No zero-error finite sharp bound, optimal error exponent, sufficiency/classification theorem, or historical novelty is accepted by this review. The source's limitations correctly state these boundaries. Parent integration and publication remain separate. Numerical/search usage remains **0 seconds**, literature queries **0**.
