# A connected counterexample to repeated tolerant exceptional peeling

Written 28 November 2026. Bounded symbolic exploration only. No numerical
process, enumeration, literature query, core edit, publication, or spawning.

Inputs:

- `overnight-local-payment-peeling.md`, SHA-256
  `1993f7da032dfd6504eb53fd43cce7572fd3317af7a9cdb69cbd6ba0ebe05628`.
- Its independent audit, SHA-256
  `1ee29e7c78a7499afb1994b9ff8233f92f0585b4a6630c2412101d5b1351bd7f`.

## Outcome

The exceptional-neighbor cascade cannot be bounded as hoped under the
existing hypotheses: the specified tolerant peeling rule can delete
essentially all matching mass. This happens on connected graphs satisfying
the actual localization definitions, the support cap, the first-wave
parameter choice, and R=O(F^(2/3)). Their original ratio even tends to
the known candidate sharp coefficient 3/2^(1/3), and their initially
discarded original index is o(F^(2/3)).

The source report's conditional comparison and first-wave theorem are
not contradicted. The first wave here loses only o(F) mass; many subsequent
waves propagate that loss into the main component. No initial exceptional
count or initial discarded budget is reused as a terminal bound.

This refutes the particular repeated deletion rule, not the existence of
a good structural partition or the desired unrestricted Randić theorem.
Indeed the whole constructed graph already has the broad structural
partition if initially excluded W vertices are admitted into the periphery.
Independent review of this new construction remains required.

## 1. Integer construction and exact fractional matching number

Let t tend to infinity through positive multiples of eight, and put

    r=t/4,
    b=t^100/4^10,
    n_i=t^270 r^i,             i=0,...,30,
    y=t^120,
    w=4t^269,
    N=sum_{i=0}^{30} n_i.

These are integers; b and all n_i are even. The useful identities are

    n_30=t^300/4^30=b^3,
    N=n_30(1+O(1/t)),
    w/n_0=4/t.

Make pairwise disjoint sets H_0,...,H_30, each with b hubs; sets
U_0,...,U_30 of sizes n_0,...,n_30; an extra hub set Y of size y;
and a seed set W of size w. Add the following edges only:

1. A perfect matching inside each U_i.
2. Every edge from U_i to H_i, for all i.
3. Every edge from U_i to H_(i+1), for i<30.
4. Every edge from W to H_0 and from W to Y.

There are no edges within or between hub sets, no edges within W, and
no other peripheral edges. This graph is simple and connected: the
alternating complete joins connect consecutive layers, and W links
H_0 to Y.

Its exact degrees are

    d(U_i)=2b+1  (i<30),       d(U_30)=b+1,
    d(H_0)=n_0+w,
    d(H_i)=n_i+n_(i-1)  (1<=i<=30),
    d(Y)=w,
    d(W)=y+b.

The fractional matching number is exactly

    F=N/2+16b+y.                                         (1)

For the lower bound, match every vertex of H_0 and Y into distinct W
vertices, possible because w>y+b for large t. For each i=1,...,30,
use b/2 internal matching pairs in U_i, match their b endpoints to H_i,
and retain all other U_i matching edges. Retain all U_0 matching edges.
This is an integral matching of size N/2+15b+b+y.

For the upper bound, use fractional vertex-cover weights 1/2 on all U_i,
1/2 on H_i for i>=1, 1 on H_0 and Y, and 0 on W. Every edge has endpoint
weights summing to at least one, and the total weight is N/2+16b+y.
Summing these inequalities against any feasible fractional matching proves
the upper bound directly. Thus no matching solver or asymptotic guess is
needed for (1).

In particular

    F~b^3/2~t^300/(2*4^30).

The internal U matching alone supplies feasible mass f=N/2=(1-o(1))F.

## 2. Exact localization and cap membership

Use the actual original thresholds

    a=F^(1/4), A=F^(3/8), B=F^(5/6),
    delta=F^(-1/48).

Their t-scales are respectively t^75, t^(225/2), t^250, and
t^(-25/4), up to fixed positive constants.

All H_i degrees have scale at least t^270, and Y degrees have scale
t^269. These exceed B. No other vertices exceed B. Thus the actual
high-degree set is exactly

    H=H_0 union ... union H_30 union Y.

Every U_i vertex has degree of scale t^100, between a and A. Its
only neighbor outside H is its internal matching partner, so its
nonhub fraction is O(t^(-100))=o(delta). Therefore all U_i belong to
the actual good set. A W vertex has degree y+b~t^120, which exceeds
A but is below B, so W is excluded from both sets. Consequently the
actual selected peripheral set is exactly U=union_i U_i.

Now choose the source report's allowed parameters with

    epsilon=1/300 < 1/288,
    L=F^(1/300), theta=tau=F^(-1/300),
    A_0=F^(1/3)L.

The support cap A_0 has scale t^101, so it retains every internal
matching edge: all U degrees are O(t^100). Also delta=o(theta).
The initially excluded high-degree nonhub vertices are precisely W;
their degrees exceed 4a. The initial exceptional-count bound can be
chosen as

    N_0=31b+y+w=O(t^269)=o(F).

This satisfies the source's much looser localization upper bound
O_C(F^(47/48)). Thus there is no incompatibility with its first-wave
hypotheses.

## 3. Original Randić scale and the initially discarded budget

Write d_i=d(U_i), D_0=n_0+w, and D_i=n_i+n_(i-1) for i>=1.
Direct original-degree edge counting gives

    R = sum_i n_i/(2d_i)
        +sum_i b n_i/sqrt(d_i D_i)
        +sum_{i=0}^{29} b n_i/sqrt(d_i D_(i+1))
        +b w/sqrt(D_0(y+b))
        +y w/sqrt(w(y+b)).                             (2)

The final group's matching contribution is
n_30/[2(b+1)]~b^2/2. Its edges to H_30 contribute

    b n_30/sqrt((b+1)(n_30+n_29))~b^2.

The sum of earlier matching contributions is O(b^2/r). For each earlier
group, its own-hub contribution is at most sqrt(b n_i). Summing their
geometric sequence gives O(b^2/sqrt(r)). A group-to-next-hub contribution
is at most sqrt(b n_i)/sqrt(r); summing gives O(b^2/r).

For the seed terms,

    b w/sqrt(D_0(y+b)) = O(t^174),
    y w/sqrt(w(y+b))~sqrt(yw)=2t^(389/2).

Both are o(b^2), since b^2 has scale t^200. Therefore

    R=(3/2+o(1))b^2,
    R/F^(2/3) -> (3/2)2^(2/3)=3/2^(1/3).              (3)

In particular this is in the assumed bounded-ratio regime for a fixed
C. The only edges absent from the initially selected induced graph are
W-H_0 and W-Y. The initial Y vertices are selected hubs but become
isolated in that induced graph. Thus the initial discarded index is
exactly the last two terms of (2), and

    R_rest~2t^(389/2)=o(F^(2/3)).                        (4)

The original edge count is Theta(b n_30)=Theta(F^(4/3)); the seed
W-Y edges number 4t^389=o(t^400), and other early layers are lower
order. This is consistent with all accepted scale estimates.

## 4. Exhaustive tolerant peeling deletes every layer

All comparisons here use original degrees, as in the source rule.
From (1),

    tau*t -> (2*4^30)^(1/300)=2^(61/300)<2.

Hence tau<2/t and theta<1/3 for all sufficiently large t. Also
4/(t+4)>2/t once t>4.

At the initial stage, every Y vertex has all its neighbors in excluded
W and is eligible for hub removal. More importantly, H_0 has exactly
w exceptional neighbors and n_0 current U neighbors, so its exceptional
fraction is

    w/(n_0+w)=4/(t+4)>tau.                              (5)

Every H_0 vertex is eligible. Eligibility cannot disappear: removing
peripheral vertices can only increase exceptional counts, and the
rule always counts original hub neighbors as exceptional regardless
of their current retention. Thus an exhaustive finite peeling process
cannot terminate with any Y or H_0 vertex remaining.

Once H_0 is gone, every U_0 vertex has at most b current hub neighbors,
versus original degree 2b+1. It fails the peripheral retention condition
because theta<1/3. Thus all U_0 vertices are eventually removed.
Their original degrees exceed 4a, so they become exceptional neighbors
for H_1. Each H_1 vertex then has exceptional fraction at least

    n_0/(n_1+n_0)=1/(r+1)=4/(t+4)>tau.                  (6)

All H_1 vertices become eligible. Repeating the same argument proves
successively removal of H_i and U_i for every i. At the final layer,
removing H_30 leaves U_30 with no remaining hub neighbors, which
certainly fails its retention condition.

These conclusions hold for every exhaustive removal order, not only a
particular synchronous order: each forced eligibility remains true until
the vertex is removed, and induction can be applied to any terminal set.
No terminal U or H vertex can survive. Therefore

    H_*=U_*=empty,
    p=N/2=(1-o(1))F,
    F_*=0.                                             (7)

The desired index comparison is vacuous on this terminal graph, since
R_*=0. It is the simultaneous near-full matching retention that fails.

## 5. Why this does not contradict the audited partial lemmas

The first hub wave consists of Y and H_0. The first peripheral wave
removes only U_0, losing n_0/2=o(F) mass. This is entirely consistent
with the source's proved first-wave bound. The subsequent 30 rounds
grow the removed peripheral count geometrically, eventually reaching
the final group of order F. They cannot be charged to N_0 as if that
count were fixed.

The final exceptional population is of order F, so the source's sufficient
condition on N_* fails. Likewise the final discarded index is all of R;
the weighted ledger is not entitled to replace it by the much smaller
initial budget (4). The construction neither violates that ledger nor
identifies a sign or coefficient error in it.

The effect is ordinary threshold propagation between two vertex types:
a removed U layer is only about a 4/t fraction of its next hub layer's
neighbors, but that exceeds tau; losing its own hub block is already
more than enough to remove the next U layer. The process takes a fixed
31-layer construction, not an unbounded number of operations hidden
in an asymptotic constant.

## 6. Limits and next mathematical boundary

The whole original graph admits the broad structural partition

    hubs = union_i H_i union Y,
    periphery = union_i U_i union W.

Its hub count is O(t^120)=o(F), its hub-internal edge count is zero,
and its only peripheral-internal edges are the N/2 matching edges,
which are o(m). Thus the existing sharp structural theorem already
applies directly to this original family. Admitting the initially
excluded W vertices prevents the deletion trigger entirely.

This is therefore an obstruction to proving a universal matching-retention
theorem for the exact tolerant deletion rule as currently defined. It is
not an obstruction to a different adaptive selection, reinstating
affordable vertices, charging global rather than local payments, or a
direct original-degree proof. The global unrestricted sharp coefficient
remains open. A valid next algorithm must change the rule or add a
substantive hypothesis; an amortized proof cannot establish (7)'s
opposite under the current assumptions.

## Delivery receipt

Only this analytical report was written. Actual numerical/search usage:
zero seconds; no numerical/search process, experiment seed, or solver. The construction
uses an explicit integral matching and fractional-cover certificate,
original-degree edge formulas, and deterministic symbolic asymptotics.
No novel or universal sharp theorem is asserted. Independent adversarial
review of this new report is pending.
