# Independent audit of local-payment peeling

Reviewed source: `research/overnight-local-payment-peeling.md`.

Accepted SHA-256:
`1993f7da032dfd6504eb53fd43cce7572fd3317af7a9cdb69cbd6ba0ebe05628`.

**PASS as a conditional partial result and obstruction.** The weighted
ledger, tolerant index comparison, exceptional-count condition, first-wave
mass bound, and connected zero-tolerance obstruction are correct. The
source does not prove that the required exceptional-count estimate
survives all waves, and therefore does not prove the unrestricted sharp
Randić constant. No mathematical correction is requested.

This audit was symbolic; no numerical process was needed for this
mathematical check. The separately authorized harmonic exploration run is
recorded in `harmonic-outside-search-plan.md`, rather than attributed to
this proof audit. No core edit, publication, or literature-priority decision
was made. This is an agent audit, not formal verification or human review.

## 1. Weighted discarded-edge ledger

For each lost matching-support edge, choose one deleted endpoint in U_0.
The selected-endpoint sum Q=sum z_e d_(u_e) is at most the original
degree volume of deleted U_0 vertices, because selected incident weight
is at most each vertex's fractional load, hence at most one.

At its deletion, each such vertex has already lost more than
kappa*d_u original hub edges, where kappa=theta-delta>0. These losses
occurred at earlier hub removals while the peripheral vertex was still
present. The charged C_v definition includes precisely these edges;
each has one hub endpoint and is charged once. Consequently

    Q <= number_of_charged_edges/kappa.

Multiplication of an edge's original weight by sqrt(d_v), at its hub
endpoint v, leaves 1/sqrt(d_u). Since d_u<=A_0 on U_0, multiplying
S by sqrt(A_0) dominates the unit count of all charged edges. Thus
Q<=sqrt(A_0)S/kappa. Vertices outside U_0 can be removed during the
sequence but are not needed in this accounting.

The other endpoint of every lost matching edge is also in U_0, so its
degree is at most A_0. Cauchy gives T<=sqrt(Q A_0 p). Weighted Cauchy
with z_e<=1 gives p^2<=R_M T. For p>0, squaring and cancelling p
therefore yields

    p^3 <= R_M^2 A_0^(3/2)S/kappa.

For p=0 no division is performed. A bound d_v<=D_* on removed hubs
gives S<=sqrt(D_*)R_C. The lost matching edges and charged hub edges
are disjoint and absent from the final induced graph, so
R_M+R_C<=R_disc. The elementary maximum at R_M:R_C=2:1 gives
R_M^2R_C<=(4/27)(R_M+R_C)^3. Taking cube roots proves exactly the
source's equation (3), with powers sqrt(A_0), D_*^(1/6), and
kappa^(-1/3).

The source correctly uses final R_disc, not the initial discarded
budget. This is important: the new removals contribute to that final
quantity and may be large.

## 2. Tolerant index comparison

For a retained hub with c>0 current peripheral neighbors, its original
neighbor partition is exhaustive: current U, excluded nonhubs of degree
at most 4a, and exceptional neighbors. The exceptional count includes
all original hub neighbors, including retained hubs.

Temporarily erasing the exceptional neighbors changes its denominator
by a factor at most (1-tau)^(-1/2). The remaining degree is exactly
c plus the count of low-degree excluded neighbors. Their average
reciprocal square-root degree is at least 1/(2sqrt(a)), while the
average over retained U is at most 1/sqrt(a). Thus the previously
proved half-mean sufficient local payment criterion applies. It bounds
the final c-denominator cross contribution by the intermediate original
degree contribution of both U and low-degree excluded neighbors.

The actual final hub degree is at least c, so it only decreases that
upper bound. Recomputed peripheral denominators add at most a factor
(1-theta)^(-1/2). Therefore the final cross contribution is at most
[(1-theta)(1-tau)]^(-1/2) times the sum of the two original edge
budgets. The surviving U-internal factor is at most (1-theta)^(-1).
All those original edge classes are disjoint. Final hub-internal
contributions are bounded separately by |H_*|/2. This proves the stated
maximum-factor comparison. Hubs with c=0 and the case of no low-degree
excluded neighbor are handled without defining an empty mean.

This comparison needs only terminal peripheral degree retention and
terminal exceptional tolerance. It does not claim matching retention.
For theta,tau tending to zero its multiplier tends to one; the additive
hub term is separate and becomes negligible in the intended scale.

## 3. Conditional cascade and first wave

If N_* bounds the specified excluded high-degree nonhub count plus
the original hub count at every stage, then every removed hub satisfies

    tau*d_v < q_exc(v) <= N_*.

Hence D_*=N_*/tau is valid in the ledger. Using R_disc<=R<=CF^(2/3)
and A_0=F^(1/3)L, the sixth power of the resulting p/F bound is
controlled by a constant times

    (N_*/F)L^3/[tau(theta-delta)^2].

This proves the stated sufficient little-o condition. It also explains
why a bound merely at the initial stage cannot be reused after many
peripheral vertices become exceptional.

Initially, a nonhub vertex of degree above 4a excluded from U must be
above the upper band A or lie in the counted bad set; it cannot be
below a. The displayed N_0 bound correctly combines those estimates
with the hub count. Some overlap is harmless in an upper bound.

Only capping matching support preserves the full initial graph U and
does not increase N_0. Its mass loss is at most 2m/A_0. Removing only
the initially failing hubs, then failing peripheral vertices, permits
D_*=N_0/tau throughout that first wave. The degree threshold for
peripheral deletion depends on remaining hubs, so the specified order
is a legitimate application of the ledger.

For L=F^epsilon and theta=tau=F^(-epsilon),
0<epsilon<1/288 ensures delta=o(theta). The three factors after R
have exponents

    1/6+epsilon/2,
    47/288+epsilon/6,
    epsilon/3,

whose sum with 2/3 is 287/288+epsilon. Thus the asserted first-wave
loss is O_C(F^(1-1/288+epsilon))=o(F). The support-cap and initial
localization losses are also o(F). The source correctly refrains from
applying the terminal index comparison after this single incomplete wave.

## 4. Connected zero-tolerance obstruction

For s a positive multiple of six, all group sizes, internal matchings,
and clique parity conditions are valid. Each block has enough matched
peripheral pairs to match all its b=s^2 hubs, after which remaining
peripheral pairs and the even clique can be matched internally.
This proves the exact fractional optimum

    F=(s^6+9s^2+s^3)/2.

The displayed degrees are correct. Relative to this F, the localization
thresholds have scales s^(3/2), s^(9/4), and s^5. Therefore the hubs
of degree Theta(s^6) are exactly H, peripheral vertices of degree
Theta(s^2) are exactly U, and clique vertices of degree Theta(s^3)
are excluded from both. The peripheral nonhub fraction is O(s^(-2)),
much smaller than delta=Theta(s^(-1/8)). Thus this is an obstruction
for the actual selected sets, not an incompatible abstract partition.

Each hub's one excluded neighbor is w. The mean ratio tends to zero,
whereas the necessary local payment ratio tends to 1/2. All hubs are
therefore locally unpaid. Direct expansion of the exact inflation and
discarded cross formulas gives respectively

    Gamma ~ (27/2)s^(-2),
    R_HW ~ 27s^(-5/2).

I also reconstructed the full original index: peripheral matching
contributes (1/2+o(1))s^4, retained cross edges (3+o(1))s^4, and
the modified clique contributes (1/2+o(1))s^3. Its exact clique term
is (D-2)/2+sqrt((D-1)/(D-1+9b)), as stated. Thus R~(7/2)s^4,
while R_rest~s^3/2=o(F^(2/3)). The graph is connected through w.

Deleting all unpaid hubs forces every peripheral vertex to fail any
theta<1 retention rule, losing its a/2~F retained matching mass.
Keeping those peripheral vertices instead leaves their matching edges
with degree-one endpoints and recomputed index a/2, much larger than
the original scale. Both alternatives validate the claimed obstruction.
The global desired payment need not fail here: Gamma is already
negligible, and the clique supplies a much larger discarded budget.

The tolerant rule has exactly one exceptional neighbor per hub in this
example. If tau*c tends to infinity no hub is removed, while the
initial peripheral fraction satisfies its retention test. This accurately
illustrates why an error tolerance avoids this particular failure,
without proving the full cascade condition for arbitrary graphs.

## Disposition

The finite deductions and the obstruction pass at the recorded hash.
The remaining missing theorem is control of the exceptional-neighbor
cascade sufficient to preserve almost all matching mass at the same
time as the coefficient-one index comparison. Neither the first-wave
estimate nor the connected example supplies that theorem. No stronger
general Randić claim should be promoted from this report.
