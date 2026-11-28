# Independent audit: bounded-defect incomplete fractional-perfect core joins

Written 2026-11-28. **PASS at the exact source hash below.** No
blocking error was found in the feasible matching construction,
original-degree envelope, finite constants, or transfer to actual
fractional matching mass. This accepts the stated fixed-parameter
family theorem, not a universal graph remainder improvement.

Reviewed source:

    research/overnight-randic-incomplete-core.md
    SHA-256 a07414fa565ce31f0601cc5b831d7d1251db2ac2ee7ebde7e9051f1243e82be4

Only this assigned review was written. Symbolic reconstruction only;
numerical/search experiment time zero, queries zero, seeds none.
No numerics, delegates, source/core edits, publication or commit.
The 20-minute limit is a bound, not a claimed duration. The earlier
complete-join theorem was not needed as an assumed inequality: all
steps of this extension were reconstructed directly. Historical
novelty and external human peer review are not certified.

## 1. Matching construction and actual mass bracket

Assume exactly the stated graph model: a fractional-perfect core C
of order n and average internal degree at most Q>=1, b hubs with
1<=b<=n, arbitrary hub edges, and at most d missing hub neighbors
at each core vertex, where d is a nonnegative integer. There are
no additional vertices or edges. The core has no isolate, so n>=2
and its retained fractional perfect matching alone gives F>=n/2>=1.
The vertex-load bound gives F<=N/2 for N=n+b.

When b>d, every core cross degree a_i>=b-d>0. Put
alpha=(b-d)/n. The assumptions imply 0<alpha<=1. The proposed
weight alpha/a_i on each actual cross edge gives core vertex i
exactly alpha cross load. Each such edge has weight at most 1/n;
a hub has at most n cross neighbors, so its total load is at most
one. Scaling the core fractional perfect matching by 1-alpha gives
each core vertex the remaining load 1-alpha. Hub-internal weights
are zero. Thus the construction is feasible even with nonuniform
cross degrees and an arbitrary hub graph.

Its cross mass is alpha n and its internal mass is
(1-alpha)n/2, hence its total is

    (n+b-d)/2=(N-d)/2.

This proves the bracket (N-d)/2<=F<=N/2 without asserting equality
at half-order. At b=n,d=0, alpha=1 and the core weights vanish;
the construction remains valid. The d-isolated-hub example attains
the lower bracket: the other b-d hubs form a complete join with
the fractional-perfect core and can be saturated by the same
construction with d=0; all N-d active vertices are saturated and
the isolated hubs contribute no matching mass.

## 2. Original-degree lower envelope

Let r_i be the core internal degrees and let actual original core
degrees be d_i=a_i+r_i. They satisfy d_i<=b+r_i. For a fixed
fractional perfect matching z inside C, the unit endpoint loads
and AM-GM give

    T=sum z_il sqrt(d_i d_l)
      <=(1/2)sum_i d_i<=n(b+Q)/2.

Weighted reciprocal Cauchy therefore gives used core contribution
at least (n/2)^2/T>=n/[2(b+Q)]. These are original graph weights;
unused core edges are only discarded as nonnegative terms. No
degree bound on an individual r_i is introduced.

Every hub original degree is at most N-1. For b>d, summing only
the actual a_i cross edges incident to each core vertex gives

    R_cross>=sum_i a_i/sqrt((b+r_i)(N-1))
       >=(b-d)/sqrt(N-1) sum_i (b+r_i)^(-1/2)
       >=n(b-d)/sqrt((b+Q)(N-1)).

The last step uses convexity followed by the upper average-degree
cap. All coefficients are nonnegative, and all denominators are
positive. Weakening N-1 to N gives exactly source (5). There is
no completed-graph index transfer, and no absent edge is counted.

## 3. Scalar expansion and square completion

With x=b+Q, the core term is N/(2x)-b/(2x), whose loss is at
most 1/2. The cross term in the weakened envelope expands exactly as

    (N-b)(b-d)/sqrt(xN)
       =sqrt(Nx)-(Q+d)sqrt(N/x)
                             -b(b-d)/sqrt(xN).

This verifies source (6), including both the sign and coefficient
of the missing-cross allowance. For s=Q+d, y=sqrt(x/N^(1/3))
and w=1-1/y, the exact factorization is

    y+1/(2y^2)-3/2=w^2(2y+1)/2>=w^2/2.

Also sqrt(N/x)=N^(1/3)(1-w). The remaining correction is at
least N^(2/3)w^2/2+sN^(1/3)w, whose minimum over all real w
is -s^2/2. Relaxing the actual domain w<1 only weakens the
bound. Source (7) consequently holds uniformly for every x>0.

## 4. Remaining cross-volume constant

If R>=(3/2)N^(2/3), the proposed lower N-bound is immediate
because its correction terms are nonnegative. In the other case,
consider b>=2d. Then b-d>=b/2, n>=N/2, and
x=b+Q<=(Q+1)b. The cross envelope gives

    R>=sqrt(Nb)/[4sqrt(Q+1)].

Combining with R<(3/2)N^(2/3), then squaring positive terms,
gives b<36(Q+1)N^(1/3). This case includes all b>=1 when d=0.

If instead d<b<2d, simply b<2dN^(1/3), since N>=1.
Both cases imply b<H_0N^(1/3), with
H_0=36(Q+1)+2d. Since x>=b and b>d,

    0<=b(b-d)/sqrt(xN)
       <=b^(3/2)/sqrt(N)<H_0^(3/2).

Adding this to the verified losses gives exactly

    R>=(3/2)N^(2/3)-sN^(1/3)-C_0,
    C_0=s^2/2+H_0^(3/2)+1/2.

No near-natural-scale hypothesis or asymptotic expansion is needed.

## 5. Transfer uses both sides of the actual F bracket

For b>d, the matching bracket gives 2F<=N<=2F+d. Thus the
positive leading term satisfies

    (3/2)N^(2/3)>=K_*F^(2/3),

while subadditivity of the nonnegative one-third power bounds the
negative correction in the needed opposite direction:

    -sN^(1/3)>=-s(2F)^(1/3)-s d^(1/3).

These comparisons prove source (2). In particular they neither
replace F by half-order without justification nor use its lower
bracket on the wrong side of a negative term.

For the separate b<=d regime, no cross lower bound is used. Here
b+Q<=s and F<=N/2<=n, so

    R>=n/[2(b+Q)]>=F/(2s).

Writing u=F^(1/3),

    F/(2s)-K_*F^(2/3)
       =F^(1/3)[u^2/(2s)-K_*u]
       >=-(K_*^2s/2)F^(1/3)
       >=-3sF^(1/3).

The strict coefficient comparison K_*^2<6 is equivalent to
27<32, so the source's final weakening is valid. This proves
source (3) even when all cross edges are absent and every hub is
isolated. When d=0 the b<=d regime is empty.

Finally F>=1 permits replacing the additive constant
C_0+s d^(1/3) by the same coefficient times F^(1/3).
Since 2^(1/3)<3, the stated

    C_(Q,d)=3s+C_0+s d^(1/3)

covers both regimes. This proves source (4) with precisely its
claimed parameter dependence.

## Verdict and limits

**PASS**, no blocking revisions requested, for source hash
`a07414fa565ce31f0601cc5b831d7d1251db2ac2ee7ebde7e9051f1243e82be4`.
The theorem establishes a uniform one-third-order correction in the
specified fixed-Q, fixed-d family, without regularity or a maximum
core-degree assumption. The nonuniform feasible matching and
original-degree missing-edge accounting are both valid.

The constants depend on Q,d; growing parameters do not give an
absolute universal one-third error. Fractional-perfect core support,
b<=n, and absence of extra satellites remain genuine assumptions.
The inherited matching-core sequence shows that one-third order is
necessary inside this family, but gives no priority to the extension
or optimality of its constants. This audit promotes no universal
exponent change, full graph classification, historical novelty, or
external human peer review.
