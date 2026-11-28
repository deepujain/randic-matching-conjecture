# A stronger finite harmonic envelope and an obstruction above 3

Written 2026-11-28. This bounded analytical continuation proves

    H >= sqrt(8F)-185/6,

for every finite simple graph, with `H` its ordinary harmonic index and `F` its maximum fractional matching number. More precisely,

    F >= 10H+6  implies  8F <= H^2+(185/3)H+33.          (1)

It also supplies a family with

    sqrt(8F)-H -> 31/8 = 3.875.

Thus the proposed universal constant 3 is false. The best constant remains open; neither `185/6` nor `31/8` is claimed optimal. The construction is an elementary variant of the previously attributed published join construction, with no novelty claim. Exact-artifact independent review is pending.

## Scope and inputs

Only this note and its isolated deterministic diagnostic script are written by this assignment. No core files, publication, spawning, or external communication are in scope. The optional diagnostic budget is a new maximum of 30 seconds, independent of the preceding assignment's settled zero use.

The starting inputs are `overnight-harmonic-next.md` (SHA-256 `dbad06a3b22e27bd3a0a3bacdff61bc3244621b5e502450d046e03fc3536e5e0`), `overnight-harmonic-constants.md` (SHA-256 `3f09593fa4e214c126fa6a94c10d264b07eea7df02a35c8ec816187c80c85a95`), and `overnight-harmonic-remainder.md` (SHA-256 `17f3fab5742dae75ffb28810ddbee96ffa8ea043e8d707ae3a5cc605ddd8dc62`). The prior note proves the conservative additive constant 285; this note changes its hub-charge estimate rather than assuming its conclusion.

The plan is to obtain an explicit degree cutoff from the existing prefix lemma, retain the effective-hub Cauchy estimate, replace its additive charge error by a multiplicative charge, and check every remaining finite case. The counterfamily is checked separately from the universal proof. No literature priority decision is attempted.

## 1. A cutoff with controlled count

Edgeless graphs satisfy the theorem directly. Otherwise `H>=1`. All degrees below are original graph degrees, including after fractional matching weights are removed. Set

    Q=5H/3,   K=Q+1,   D=25H/12+5/4.

Then

    |{v:d_v>D}| <= K,   Q <= 4D/5.                    (2)

To prove the count, order vertices by decreasing degree after discarding isolated vertices and set `j=ceil(5H/3)`. If `j>=n`, then `n<=j<=K`. Otherwise the degree-prefix lemma from the first input, with next degree `D_j`, gives

    H >= j-j(j-1)/(2D_j),
    D_j <= j(j-1)/[2(j-H)]
        <= [(5H/3)+1](5H/3)/[2(2H/3)]
        = D.

Hence every vertex of degree above `D` is among the first `j<=K` positions. The second part of (2) follows immediately from the displayed formulas.

## 2. Effective hubs and retained mass

Let `A={v:d_v>D}`, `B=V\A`, and `k=|A|<=K`. Start with an optimal fractional matching and zero its weights on edges meeting `A`. The retained feasible fractional matching has mass

    P >= F-k >= F-K.                                  (3)

This follows by summing matching capacities over `A`; each removed edge is counted at least once. Suppose `P>0`. Write `ell_v` for the retained load on `v in B`, and `y` for the full original harmonic contribution of `E(B)`. Thus `0<=ell_v<=1`, `sum_B ell_v=2P`, `y>0`, and

    e(B) <= Dy.

Define the effective hub count

    w=sum_{u in A}min{1,d_u/(2P)}.

Exactly as in the previous note, the reciprocal factor in weighted Cauchy satisfies

    T=(1/2)sum_{v in B}ell_v d_v <= e(B)+Pw.

The internal-neighbor term is at most `e(B)`. A fixed `u in A` contributes at most `(1/2)min{d_u,2P}` to the remaining degree sum. Weighted Cauchy and the retained edge weights being at most one now imply

    P^2 <= yT <= Dy^2+Pwy,
    w >= P/y-Dy/P.                                    (4)

No induced-subgraph degrees have replaced original degrees in this argument.

## 3. A multiplicative hub charge

For `u in A`, at most `k-1<=K-1=Q` of its neighbors are outside `B`. Every neighbor in `B` has degree at most `D`. Its harmonic contribution on cross edges to `B` is therefore at least

    c(d_u)=2(d_u-Q)/(d_u+D).

Assume now that `P>=4D`, and put

    alpha=2(2P-Q)/(2P+D),   0<alpha<2.

For every real `d>=D`,

    c(d) >= alpha min{1,d/(2P)}.                       (5)

Here is a full scalar verification. On `[D,2P]`, the ratio of the left side to `d/(2P)` equals

    g(d)=4P(d-Q)/[d(d+D)].

The sign of its derivative is the sign of `-d^2+2Qd+QD`. That polynomial has exactly one positive root, and the derivative changes there from positive to negative. Thus `g` has no interior minimum, and it suffices to compare endpoints. At `2P`, `g(2P)=alpha`. At `D`, put `x=P/D>=4` and `r=Q/D<=4/5`; the assertion `g(D)>=alpha` is equivalent to

    x(1-r)(2x+1) >= 2x-r.

The left side minus the right side decreases with `r`, since its coefficient of `r` is `1-x(2x+1)<0`. At `r=4/5`, it equals

    (2x^2-9x+4)/5=(2x-1)(x-4)/5 >= 0.

For `d>=2P`, the function `c(d)` increases, so `c(d)>=c(2P)=alpha`. This proves (5), including the endpoint `P=4D`.

Cross edges attached to different vertices of `A` are distinct and are disjoint from `E(B)`. Summing (5) gives

    H >= y+alpha w.

Using (4),

    H >= (1-alpha D/P)y+alpha P/y.

Both coefficients are positive: `alpha<2` and `P>=4D` give `1-alpha D/P>1/2`. The arithmetic-geometric mean inequality therefore yields

    H^2 >= 4alpha P-4alpha^2D.

Finally,

    4alpha P=8P-8P(Q+D)/(2P+D) >= 8P-4(Q+D),
    4alpha^2D <= 16D,

so

    H^2 >= 8P-4Q-20D.                                 (6)

Unlike the earlier additive charge estimate, the loss in (6) is linear in the cutoff parameters.

## 4. The finite envelope and all boundary cases

If `F>=10H+6`, then `F-K>=4D`, because

    K+4D=10H+6.

Thus (3) ensures the assumptions `P>=4D>0` used above. From (3) and (6),

    8F <= H^2+8K+4Q+20D
        = H^2+(185/3)H+33,

proving (1). Since `33<(185/6)^2`, its right side is at most `(H+185/6)^2`.

If `F<10H+6`, then

    8F < 80H+48 < (H+21)^2,

where the second strict inequality follows from

    (H+21)^2-(80H+48)=(H-19)^2+32>0.

Since `21<185/6`, this case also gives the announced universal constant. This split covers `P=0` and every case in which the assumptions used to divide by `P,y` were not established. The edgeless case was handled before defining the partition. No finite numerical check is used in the proof.

Via the known inequality `r<=2F` for adjacency rank, the same result gives `H>=2sqrt(r)-185/6`. This is a consequence of the established bridge, not a new rank-to-matching claim.

## 5. An explicit obstruction to constant 3

Let `b` be a positive even integer, put `a=4b^2`, and form

    G_b = K_b join [((a-b)/2)K_2 disjoint union bK_1].

Thus there are `b` clique hubs, `a-b` vertices paired into disjoint matching edges, and `b` further vertices with no edges inside that side. Every hub is adjacent to every vertex on the other side. This graph is connected. Match each hub to a distinct one of the `b` singleton vertices, and use all `(a-b)/2` matching edges. This is a perfect matching, so the vertex-capacity bound and this feasible matching give

    F=(a+b)/2=2b^2+b/2.

The respective degrees are `a+b-1` at hubs, `b+1` at paired vertices, and `b` at singleton vertices. Counting the four edge classes gives exactly

    H=(a-b)/[2(b+1)]
      +2b(a-b)/(a+2b)
      +2b^2/(a+2b-1)
      +b(b-1)/[2(a+b-1)].                             (7)

For `a=4b^2`, the four terms in order expand as

    2b-5/2+O(1/b),
    2b-3/2+O(1/b),
    1/2+O(1/b),
    1/8+O(1/b).

Consequently,

    H=4b-27/8+O(1/b),
    sqrt(8F)=4b+1/2+O(1/b),
    sqrt(8F)-H -> 31/8.

Every valid universal additive constant must therefore be at least `31/8`; this rigorously rules out 3. A concrete finite example already occurs at `b=4`, `a=64`: it has 68 vertices, `F=34`, and

    H=188476/14271,
    (H+3)^2 < 272=8F.

The exact rational inequality is a finite certificate in addition to the asymptotic proof; its arithmetic is reproduced by the isolated script accompanying this note. The two distinct changes from the earlier family are adding all hub-clique edges and allowing `b` singleton vertices on the large side. Merely making the hubs a clique while keeping every large-side vertex paired gives only the weaker limiting obstruction `27/8`.

## Limits, review, and diagnostic receipt

The optimal additive constant remains undetermined. The proved interval from this note is

    31/8 <= C_opt <= 185/6.

The general cutoff and scalar comparison suggest further optimization, but this note does not assert an extremal classification. The established published join construction remains prior art; no novelty of this variant or the proof is claimed. Independent exact-artifact review, source-priority review, human review, and proof-assistant verification are separate gates.

The single diagnostic command was `python3 research/check_harmonic_finite_envelope.py`, run with a 1,000 ms process timeout. Script SHA-256: `0523ecc60a11440fba180a8b7212b426706335ac1807967707c1ff91c873eb04`. Its measured internal diagnostic duration was 0.000086083 seconds; the tool reported waiting wall time 0.000006125 seconds, which is not a separate reliable end-to-end process measurement. Conservatively charge the full one-second process cap against the 30-second pool: at most 1 second used, at least 29 seconds unspent. Seed: none. No other numerical/search diagnostic process was invoked.

The run returned the exact certificate

    b=4: 8F-(H+3)^2=1901310431/203661441 > 0.

The displayed approximate deficits for `b=2,4,6,10,100,1000` were respectively `2.872071879915`, `3.285499371646`, `3.457182685332`, `3.610860745080`, `3.846503439226`, and `3.872127556152`. These finite arithmetic checks neither enumerate general graphs nor prove the universal inequality or its asymptotic sharpness. The written matching certificate, edge count, exact formula (7), and expansion supply the family proof.

At final input refresh 2026-11-28T07:37:53Z, the first two input hashes were unchanged. The predecessor remainder note had changed to `f8e8591e16677023a7e48fcbd9f28d843604b8bc7b8a89c6e0219f22be7794c9`; this note records its original starting snapshot above. The proof here uses the explicitly restated prefix and Cauchy facts, not a claim that the predecessor artifact stayed unchanged.
