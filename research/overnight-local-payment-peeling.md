# Local-payment peeling: a weighted ledger and a zero-tolerance obstruction

Written 2026-11-28 UTC. Bounded symbolic exploration only: no numerical
process, broad literature query, core edit, publication, or spawning.
All new statements below require independent mathematical review before
integration. This note does not establish the unrestricted sharp Randić
coefficient.

Inputs read at their current hashes:

- `overnight-randic-three-scale.md`: `330a09ac77eb49b2c6d380f7a2db20005b03fc425b782a53919cea154d44a313`.
- `overnight-adaptive-trimming.md`: `9db1835f5eae8d4b2e9fbb1db141488951be419c967be16a300b077495532026`.
- `overnight-extremal-reduction.md`: `883ad49344e1974f70359d0f4aa37d29d21668660669903d1597442405cab1f9`.

## Outcome

Three concrete deductions improve the formulation of the remaining gap.

1. Deleting every locally unpaid hub is unsafe: a new connected family
   satisfies the actual localization rules and bounded Randić ratio,
   but all its hubs are unpaid by tiny amounts. Deleting them and
   restoring peripheral degree retention loses essentially all matching
   mass. Its total hub inflation is already negligible.
2. An exact weighted deletion ledger bounds lost matching mass using
   original contributions of discarded matching edges and discarded
   hub edges, rather than the global worst-case `epsilon*2m` volume.
3. A payment-aware rule gives a `1+o(1)` index comparison **if** its
   exceptional-neighbor cascade stays small. Its first wave provably
   loses only `o(F)` matching mass. Controlling all subsequent waves
   remains unproved; this note does not turn that condition into a
   theorem about all graphs.

Throughout, `R` is the ordinary Randić index, `F` maximum fractional
matching mass, and all unstarred degrees are original graph degrees.

## 1. A weighted discarded-edge ledger

Let H,U be disjoint original vertex sets. Suppose

    d_H(u) >= (1-delta)d_u     for every u in U.

Let z be a feasible fractional matching supported on E(U_0), where
`U_0 subset U` and `d_u<=A_0` on U_0. Vertices in U outside U_0 may
have larger degrees. Consider any sequence of hub removals and peripheral
removals such that a peripheral vertex is removed only when its remaining
hub degree is less than `(1-theta)d_u`, with

    0 <= delta < theta < 1,    kappa=theta-delta.

This lemma makes no assumption on the reason for a hub removal.
Write p for z-mass lost by restricting to the terminal U_*.
Let M_del be the z-support edges lost, and put

    R_M = sum_(e in M_del) 1/sqrt(d_u d_v).

For each removed hub v, let C_v be the original Randić contribution of
its edges to vertices of U_0 which are still present when v is removed
and are subsequently removed. Define

    S = sum_(removed hubs v) sqrt(d_v) C_v.

Then the finite bound is

    p^3 <= R_M^2 A_0^(3/2) S/kappa.                 (1)

If every removed hub has original degree at most D_*, and
`R_C=sum C_v`, this gives

    p^3 <= R_M^2 R_C A_0^(3/2) sqrt(D_*)/kappa.     (2)

In particular, let R_disc be the original-degree contribution of all
edges absent from the final induced graph. M_del and the charged cross
edges are disjoint sets of such edges. Thus

    p <= (4/27)^(1/3) R_disc sqrt(A_0) D_*^(1/6)
         /kappa^(1/3).                             (3)

Equation (3) uses the **final** discarded-edge budget, including newly
removed edges. Replacing it by the initial R_rest is not justified.

### Proof

Orient every lost z-support edge toward one deleted endpoint u_e, with
other endpoint w_e. Put

    Q=sum_(M_del) z_e d_(u_e).

Fractional capacities give Q at most the total original-degree volume
of deleted vertices in U_0. Every such vertex lost more than
`kappa*d_u` earlier hub edges while it was still present. Counting only
those charged edges, and using `d_u<=A_0`, gives

    Q <= (number of charged edges)/kappa
      <= sqrt(A_0) S/kappa.

Indeed an edge uv to a removed hub contributes `1/sqrt(d_u)` to S,
so multiplying by sqrt(A_0) dominates its unit count. Each charged edge
is counted once, at its hub removal. Cascading does not reuse it.

Cauchy and the other endpoint's degree cap give

    T=sum_(M_del) z_e sqrt(d_(u_e)d_(w_e))
      <= sqrt(Q A_0 p).

Weighted Cauchy followed by `z_e<=1` yields

    p^2 <= R_M T <= R_M sqrt(Q A_0 p).

For p>0, squaring and cancelling p proves (1); p=0 is immediate.
Then `S<=sqrt(D_*)R_C` proves (2). Finally
`R_M^2 R_C <=(4/27)(R_M+R_C)^3 <=(4/27)R_disc^3`
proves (3). No edge-count or global numerical search enters the proof.

This is stronger information than a fixed-epsilon volume bound when
the removed edges have a small original index contribution or when the
removed hubs have relatively small original degrees. It is not an
automatic small-loss assertion when those quantities are uncontrolled.

## 2. Payment-aware deletion with an allowed small error

Assume additionally that every vertex in U has original degree at least
`a>0`. At any stage, for a hub v, partition its original neighbors into:

- current U neighbors;
- excluded nonhub neighbors of original degree at most 4a;
- exceptional neighbors: all original hub neighbors and all other
  excluded neighbors of original degree greater than 4a.

Let q_exc(v) count the last class. Fix `0<tau<1`. Use the rules

    remove a hub if q_exc(v)>tau*d_v;
    remove u if d_(current H)(u)<(1-theta)*d_u.

Either available removal can be taken; there are finitely many vertices.
Unlike the earlier fixed-epsilon rule, the hub rule does not demand a
large surviving fraction of its full neighborhood. Arbitrarily many
discarded low-degree neighbors may remain locally affordable.

At termination, let G_*=G[H_* union U_*], with recomputed index R_*.
Then, regardless of lost matching mass,

    R_* <= K(theta,tau) R + |H_*|/2,                (4)

where

    K(theta,tau)=max{(1-theta)^(-1),
                    [(1-theta)(1-tau)]^(-1/2)}.

Thus theta,tau tending to zero give coefficient one in this comparison.
The separate issue is whether F_* remains asymptotic to F.

### Proof of the comparison

Take a retained hub v with c>0 current U neighbors. First erase all its
q_exc exceptional edges only for this denominator calculation. Its
intermediate degree D satisfies `D>= (1-tau)d_v`, so original
contributions of edges to U or to low-degree excluded neighbors inflate
by at most `(1-tau)^(-1/2)`.

Next erase the low-degree excluded neighbors. Their mean reciprocal
square-root degree is at least `1/(2sqrt(a))`, whereas the mean on
retained U neighbors is at most `1/sqrt(a)`. Hence the exact local
payment criterion from the three-scale report applies: the first mean
is at least half the second. The resulting U contribution, using
original peripheral degrees and final hub denominator sqrt(c), is at
most the intermediate contribution of U plus those low-degree edges.

The actual induced hub degree is at least c. Peripheral degrees in U_*
are at least `(1-theta)d_u`. Summing distinct cross edges therefore
bounds their recomputed contribution by
`[(1-theta)(1-tau)]^(-1/2)` times their original contribution plus
the original hub-to-low-excluded-edge budget. The U_*-internal factor
is at most `(1-theta)^(-1)`. These original edge classes are disjoint.
Finally the recomputed H_*-internal contribution is at most `|H_*|/2`.
Hubs with c=0 have no cross contribution to bound. This proves (4).

### Precisely what controls matching loss

Let N_* be an upper bound, throughout the removal sequence, on

    |H| + number of excluded nonhub vertices of degree >4a.

Every removed hub has `d_v<N_*/tau`. Combining this with (3) proves

    p <= (4/27)^(1/3) R_disc sqrt(A_0)
         (N_*/tau)^(1/6)/(theta-delta)^(1/3).       (5)

For `R<=C F^(2/3)` and `A_0=F^(1/3)L`, a sufficient condition for
`p=o(F)` is

    N_*/F = o(tau*(theta-delta)^2/L^3).             (6)

This is an explicit exceptional-count condition. No proof that (6)
holds throughout the cascade is supplied here. Removed peripheral
vertices can themselves become exceptional neighbors for remaining
hubs; the initial small count cannot be reused as N_* without proof.

## 3. The first wave is controlled for the accepted localization

For the accepted sets, `a=F^(1/4)`, `A=F^(3/8)`,
`delta=F^(-1/48)`. Initially every excluded nonhub vertex of degree
greater than 4a is either above A or belongs to the previously counted
bad set. Together with H this gives

    N_0 <= 4C^2 F^(1/2)+4C^2 F^(23/24)
           +2C F^(47/48)=O_C(F^(47/48)).

Only cap the **matching support** at `A_0=F^(1/3)L`; retain the other
U vertices in the graph. The cap costs at most `2m/A_0<=4C^2 F/L`
matching mass. It does not add exceptional vertices or require their
index contributions to be dropped.

Now remove only hubs failing the initial exceptional-neighbor test,
and then remove peripheral vertices whose hub fraction fails. Every
removed hub has degree at most `N_0/tau`, and (5) applies with N_0
to the mass lost in this first wave. For example, for any fixed

    0<epsilon<1/288,
    L=F^epsilon,   theta=tau=F^(-epsilon),

the first-wave loss is

    p=O_C(F^(1-1/288+epsilon))=o(F).

The original localization loss and support-cap loss are also o(F).
The exponent follows directly from (5): the factors after R are
`F^(1/6+epsilon/2)`,
`F^(47/288+epsilon/6)`, and
`O(F^(epsilon/3))`.

This establishes a payment-aware first-wave cleanup using a localized
index ledger. It does not establish terminal comparison (4) after that
single wave: removed peripheral vertices may make a retained hub fail
the next exceptional-neighbor test. Bounding that propagation is the
remaining substantive problem. In particular, the argument does not
claim that a slowly diverging g factor has become `1+o(1)` merely by
renaming a parameter.

## 4. New obstruction: all locally unpaid hubs can be essential

Let s tend to infinity through positive multiples of six. Make nine
blocks of `b=s^2` hubs each. Make `a=s^6` peripheral vertices, split
into nine groups of size `c=s^6/9`. Join each group completely to its
own hub block, and put a perfect matching inside every group. Finally
make a clique K_D with `D=s^3`, choose one of its vertices w, and join
w to every hub. There are no other edges. The graph is connected.

Original degrees are exactly

    peripheral: b+1,
    hub: c+1,
    w: D-1+9b,
    other clique vertices: D-1.

The whole graph has a perfect matching. In each peripheral group,
replace b/2 internal matching edges by b edges matching their endpoints
to all b hubs; keep every other internal matching edge. Independently
perfect-match the even clique. Hence exactly

    F=(a+9b+D)/2 ~ s^6/2.

Under the actual localization thresholds `F^(1/4),F^(3/8),F^(5/6)`,
H is exactly the hub set and U exactly the peripheral set for large s.
Indeed hub degree is Theta(s^6), peripheral degree Theta(s^2), and
clique degree Theta(s^3). Peripheral hub fraction tends to one faster
than delta. Thus this is an obstruction within the scale-selected
setting, not an arbitrary incompatible choice of U.

Every hub has c retained neighbors and exactly one discarded neighbor w.
Its local means obey

    mu_W/mu_U=sqrt((b+1)/(D-1+9b)) ->0,
    sqrt(c)/(sqrt(c+1)+sqrt(c)) ->1/2.

Consequently every hub is locally unpaid according to the exact
criterion, for sufficiently large s. Yet their summed inflation is

    Gamma = 9bc/sqrt(b+1) * (1/sqrt(c)-1/sqrt(c+1))
          ~ (27/2)s^(-2).

The original hub-to-w contribution is only

    R_HW=9b/sqrt((c+1)(D-1+9b)) ~27s^(-5/2).

Thus this particular local account fails, but only by a vanishing
amount. Its failure does not justify removing a hub.

The exact full original index is

    R = a/[2(b+1)]
        +9bc/sqrt((b+1)(c+1))
        +9b/sqrt((c+1)(D-1+9b))
        +(D-2)/2+sqrt((D-1)/(D-1+9b))
      = (7/2+o(1))s^4.

Therefore `R=O(F^(2/3))`. All initially discarded contribution is
the clique plus hub-to-w edges, so

    R_rest ~s^3/2=o(F^(2/3)).

Deleting all unpaid hubs leaves every peripheral vertex with zero hub
neighbors; enforcing any `theta<1` then removes all U and loses the
retained matching mass `a/2~F`. Without that peripheral cleanup, its
original matching edges acquire degree-one endpoints and have total
recomputed index a/2, so the desired comparison fails instead.

This does not repeat the earlier fixed-selection budget obstruction:
here Gamma is negligible and the desired global budget already holds.
It disproves the rule “locally unpaid implies safe to delete,” even
when initial R_rest is negligible and all the actual localization
hypotheses hold. In particular, no estimate that makes this rule's
matching loss o(F) from initial `R_rest=o(F^(2/3))` alone can be valid.

The tolerant exceptional-neighbor rule avoids this mistake: its only
exceptional neighbor per hub is w. For any tau with `tau*c->infinity`,
no hub is removed, and (4) applies directly. Its small permitted error
absorbs the insignificant unpaid amount.

## Disposition

New finite results: the weighted ledger (1)--(3), tolerant payment
comparison (4), conditional cascade estimate (5)--(6), and controlled
first-wave loss. New obstruction: zero-tolerance unpaid-hub deletion
can destroy almost all matching mass even in the accepted localization.

Still open: the exceptional-neighbor cascade bound needed to combine
near-full matching retention with the coefficient-one comparison on
arbitrary bounded-ratio graphs. The note does not promote a sharp
unrestricted theorem or a literature-priority claim.
