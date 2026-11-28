# Admission by original hub fraction: a finite criterion and an obstruction

Written 28 November 2026. Bounded symbolic work only: no numerical process,
literature query, core edit, publication, or spawning.

Inputs: `overnight-local-payment-peeling.md` at SHA-256
`1993f7da032dfd6504eb53fd43cce7572fd3317af7a9cdb69cbd6ba0ebe05628`,
its audit at `1ee29e7c78a7499afb1994b9ff8233f92f0585b4a6630c2412101d5b1351bd7f`,
and the newly proposed cascade obstruction at
`0d7521bbe44ab4d00ff6c57e0df9617fd6cbb4e10069cb0a7d0d8d37e3d1d90d`.

## Outcome and exact scope

Admitting excluded vertices instead of removing hubs can repair the known
examples, but a natural pointwise admission rule still fails badly. Fix
the original hub set H and admit every nonhub whose original neighbors
are almost entirely in H. Even admitting **all** vertices passing this
test, while keeping the original U, can produce R'/R tending to infinity
with F'~F and every retained peripheral degree unchanged.

The counterexample below uses the actual localization thresholds and
eta=F^(-1/300). Its original ratio tends to the known candidate sharp
coefficient, while the problematic gadget has only negligible matching
mass and original Randić contribution. It persists after connecting the
gadget to the main core by a single hub-to-hub edge.

This is not a counterexample to unrestricted adaptive admission. Admitting
an entire two-type batch repairs this example with the original H; or
one may promote one type to hubs before admitting the other. The failure
is requiring every admitted vertex individually to have almost all its
neighbors in the fixed original H, while retaining every initial U.

Independent review is required before promoting this new construction.

## 1. An elementary finite admission criterion

For any retained vertex set K, write d_v for original degrees, d'_v for
degrees in G[K], and

    r_v^K = sum_{uv in E(K)} 1/sqrt(d_u d_v).

For d'_v>0 set lambda_v=d_v/d'_v-1>=0. Omit isolated retained vertices
from sums involving lambda_v; they have r_v^K=0. Then

    R(G[K]) <= R_original(E(K))
               +(1/2)sum_{v in K,d'_v>0} lambda_v r_v^K.       (1)

Indeed, the inflation factor on uv is
sqrt((1+lambda_u)(1+lambda_v)) <= 1+(lambda_u+lambda_v)/2
by AM-GM. Sum over retained edges. Consequently, with R_disc the full
original-degree contribution of edges absent from G[K], a sufficient
condition for R(G[K])<=R+o(F^(2/3)) is

    (1/2)sum lambda_v r_v^K <= R_disc+o(F^(2/3)).                (2)

This finite statement is an elementary bookkeeping criterion, not a new
universal payment theorem. In particular, the final discarded budget
must remain final, and (2) is not proved automatically by admission.
Uniform degree retention d'_v>=(1-epsilon)d_v gives the familiar
weaker bound R(G[K])<=R/(1-epsilon).

For a fixed hub set H and initial peripheral set U, adding a batch S
changes the peripheral internal-edge count by exactly e(S)+e(S,U).
This cost is a global edge-count quantity. It can be negligible even
when some admitted vertices have no neighbors in H. A pointwise hub
fraction rule does not capture that possibility.

## 2. The pointwise rule under examination

Let F be the maximum fractional matching number of the original graph,
and use its actual localization sets with

    a=F^(1/4), A=F^(3/8), B=F^(5/6), delta=F^(-1/48),
    H={v:d_v>B},
    U={v:a<=d_v<=A and d_H(v)>=(1-delta)d_v}.

For eta=F^(-1/300), define maximal pointwise admission

    P_eta={v outside H : d_H(v)>=(1-eta)d_v},
    G_eta=G[H union P_eta].

Since delta=o(eta), this includes every initial U eventually. There is
no upper-degree cutoff on admission. Its retained peripheral vertices
automatically keep at least a 1-eta fraction of their original degrees.
The tempting conclusion R(G_eta)<=R+o(F^(2/3)) is false, as follows.

## 3. Exact integer graph

Let t tend to infinity through positive even integers.

### Main core

Take K_(t^1200,t^400), adding a perfect matching inside its large part.
It has a perfect matching and therefore

    F_core=(t^1200+t^400)/2,
    R_core=(3/2+o(1))t^800.

The perfect matching is obtained by matching the small part to endpoints
of t^400/2 large-part matching pairs, then retaining all other pairs.

### Negligible gadget

Make sets T, V, W, and Y as follows. T consists of t^598 hubs in t^298
blocks of t^300 vertices each. V consists of t^1004 vertices in t^298
groups of t^706 vertices each. Join each V group completely to its
corresponding T block, and add a perfect matching within each V group.

Make W of size t^1001 and join every W vertex to every T vertex. Divide
W into t^5 blocks of t^996 vertices each. For each W block make its own
Y block of 4t^594 vertices, completely joined to that W block. There are
no other gadget edges. Total |Y|=4t^599.

The exact gadget degrees are

    d_V=t^300+1,
    d_T=t^1001+t^706,
    d_W=t^598+4t^594,
    d_Y=t^996.                                             (3)

The gadget's fractional matching number is exactly

    F_gadget=t^1004/2+t^598+4t^599.                         (4)

Use all V matching edges, match every Y vertex into a different vertex
of its private W block, and match all T vertices into remaining W
vertices. Each W block has far more vertices than its Y block, and
the total number of remaining W vertices exceeds |T|. Since T is
joined to all W, these matches coexist. Conversely, cover weights
1/2 on V, 1 on T and Y, and 0 on W cover every edge, proving (4).

Initially take the disjoint union with the main core. Then exactly

    F=(t^1200+t^400+t^1004)/2+t^598+4t^599
      ~t^1200/2.                                         (5)

A connected modification is described below.

## 4. Actual memberships and failure of maximal pointwise admission

The thresholds a,A,B have scales t^300,t^450,t^1000, with leading
constants 2^(-1/4), 2^(-3/8), 2^(-5/6), respectively. Thus the actual
original hubs are exactly the main core's small part together with T.
Their degrees are t^1200 and t^1001+t^706. Y degree t^996 lies below
B; W degree has scale t^598 and also lies below B.

The actual good set U is exactly the core large part together with V.
Both degrees lie in [a,A], including the lower endpoint for V because
2^(-1/4)<1. Every such vertex has just its matching partner outside H,
an original nonhub fraction of order at most t^(-300), much smaller
than delta~constant*t^(-25). W and Y degrees exceed A.

For the larger pointwise-admission set P_eta, the same core and V
vertices still qualify. But a W vertex has outside-H fraction exactly

    4t^594/(t^598+4t^594)=4/(t^4+4).

Meanwhile eta*t^4 -> 2^(1/300)<2, so this fraction exceeds eta for
all sufficiently large t. Every W vertex is rejected. Every Y vertex
has zero original H neighbors and is rejected as well. Consequently

    P_eta=U

eventually: maximal pointwise admission adds nothing in this example.
Every retained peripheral degree is in fact preserved exactly.

## 5. Original versus induced index

By counting the four gadget edge classes, its exact original index is

    R_gadget = t^1004/[2(t^300+1)]
       +t^1304/sqrt((t^300+1)(t^1001+t^706))
       +t^1599/sqrt((t^1001+t^706)(t^598+4t^594))
       +4t^1595/sqrt(t^996(t^598+4t^594)).                  (6)

The respective scales are

    (1/2)t^704, t^(1307/2), t^(1599/2), 4t^798.

Thus R_gadget~t^(1599/2)=o(t^800). Together with (5),

    R=(3/2+o(1))t^800,
    R/F^(2/3) ->3/2^(1/3).                               (7)

After W and Y are excluded, each retained T hub has degree t^706.
The admitted gadget index is exactly

    R_gadget,eta=t^1004/[2(t^300+1)]
                 +t^1304/sqrt((t^300+1)t^706)
               =(1+o(1))t^801.                          (8)

Therefore

    R(G_eta)/R(G)=(2/3+o(1))t -> infinity.                (9)

The initial omitted matching mass is only O(t^1004)=o(F), so F(G_eta)~F.
The original R_disc consists of the T-W and Y-W terms in (6), which
is o(F^(2/3)). The induced graph still has its structural regime:
the main core supplies Theta(t^1600) edges, while the retained hub
count is O(t^598)=o(F) and internal edges are o(t^1600). Hence its
large induced index is the same kind of analytical inflation obstruction,
not a failure of matching localization or induced structural edge counts.

## 6. Connected version

Add one edge between a main-core hub and a T hub. The graph becomes
connected. Both endpoints remain above B; no nonhub's degree or hub
neighborhood changes. Every membership conclusion above is unchanged.
The bridge is retained by G_eta.

F increases by at most one: deleting the bridge weight from any
fractional matching leaves a matching in the previous disjoint graph,
and its weight is at most one. Thus (5) and eta's asymptotics persist.
The two hub degrees change by one before and after admission, with
relative changes tending to zero; the bridge itself has vanishing
weight. All index asymptotics (7)-(9) remain valid.

## 7. Two repairs of this particular gadget

The counterexample is not an impossibility theorem for fixed-hub admission.
One can admit W and Y together while keeping the original H. The only
new peripheral-internal edges are W-Y, numbering 4t^1595. The original
graph's edge count is asymptotic to t^1600, so this addition is o(m).
All original vertices are then present, their degrees are exact, and
R'=R. The broad structural partition has |H|=o(F), hub-internal edges
zero (one after connecting), and peripheral-internal edges o(m).

Alternatively promote Y to hubs, then admit W: W's entire neighborhood
lies in T union Y. The enlarged hub count is O(t^599)=o(F), there are
no edges between these hub types, and the peripheral internal edges
remain just matching edges. This also restores original degrees and
the structural regime.

The pointwise test rejects the useful batch because Y itself has no
original H neighbors, and W has a small but deliberately above-threshold
fraction of neighbors in Y. Global internal-edge admission accounting
can afford the whole batch. This is why merely widening the original
peripheral degree cap or admitting all individually near-H vertices
does not capture the needed repair.

## Disposition

Completed: an elementary finite weighted-leakage criterion, and a precise
connected counterexample to maximal pointwise admission into a fixed
original hub partition while retaining every initial U. Its original
bounded ratio, exact matching certificates, actual threshold memberships,
index scales, and possible repairs are explicit.

Not completed: a universal batch-admission or role-promotion rule with a
proved internal-edge budget and coefficient-one index comparison. The
whole-graph structural theorem already handles this example; neither its
truth nor the unrestricted sharp coefficient is contradicted. No novelty
claim follows. Only this report was written; numerical/search use was zero.
