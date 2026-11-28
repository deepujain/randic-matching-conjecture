# Harmonic index and fractional matchings

Let G be a finite simple undirected graph, with original degrees d(v), harmonic index

    H = sum_(uv in E) 2/[d(u)+d(v)],

maximum fractional matching mass F, and real adjacency rank r. The ordinary harmonic index here is different from the Randić index R. This note establishes

    F <= ceil(H)[ceil(H)+1]/2,
    H >= 2sqrt(2) sqrt(F) - 185/6.

The second statement has an explicit absolute error, valid for every graph. The constant 185/6 is conservative and is not claimed optimal. Its leading coefficient 2sqrt(2) is optimal as F tends to infinity. Consequently

    H >= 2sqrt(r) - 185/6,

with optimal leading coefficient two. These are finite bounds with an additive error; their leading coefficients are asymptotically optimal. A single edge has H=F=1 and r=2.

The construction attaining the leading coefficient is published prior art. The lower-bound proof and literature comparisons are retained in the overnight reports. Publication priority remains unconfirmed; no external human referee or proof-assistant verification is claimed.

Current strongest conclusions also include **H > sqrt(8F)-31/8 for F >= 7,777,636**, and universal asymptotic deficit exactly **31/8**, also for 2sqrt(r)-H. The same finite constant at every smaller mass is not established here. Sections 1-5 give the simpler all-mass bound; sections 9-11 distinguish historical asymptotic stages from the current eventual theorem. The [claim ledger](CLAIMS.md) and [full review](research/FULL-REVIEW.md) summarize the scopes.

## 1. The degree-prefix bound

Remove isolates and sort vertices by nonincreasing original degree. For 1<=k<n let A be the first k vertices, B the rest, and D the largest degree in B. Split H=H_A+H_B into edges touching A and edges within B.

For a cross edge uv with u in A, d(u)>=d(v), so its harmonic weight is at least 1/d(u). An internal A edge loses at most 1/D relative to the two endpoint charges:

    1/d(u)+1/d(v)-2/[d(u)+d(v)] <= 1/min(d(u),d(v)) <= 1/D.

Each vertex in A has total endpoint charge one. Thus

    H_A >= k-e(A)/D >= k-k(k-1)/(2D).                 (1)

Any feasible fractional matching has mass at most k on edges touching A. The remaining mass is at most e(B)<=D H_B, because each B edge has harmonic weight at least 1/D. Therefore

    F <= D(H-k)+k(k+1)/2.                            (2)

Take k=ceil(H). If k<n, discard the nonpositive first term. If k>=n, use F<=n/2 directly. For an edgeless graph H=F=0. This proves the ceiling bound.

For a nonempty graph, d(u)+d(v)<=m+1 on every edge, so H>=2m/(m+1)>=1. Since ceil(H)<H+1, the ceiling bound gives

    F < (H+1)(H+2)/2 <= 3H^2,
    H > [sqrt(1+8F)-3]/2.

In particular H>=sqrt(F/3). This coarse scale will be used below.

## 2. A cutoff with controlled count

Edgeless graphs satisfy the theorem directly. Otherwise `H>=1`. All degrees below are original graph degrees, including after fractional matching weights are removed. Set

    Q=5H/3,   K=Q+1,   D=25H/12+5/4.

Then

    |{v:d_v>D}| <= K,   Q <= 4D/5.                    (2)

To prove the count, order vertices by decreasing degree after discarding isolated vertices and set `j=ceil(5H/3)`. If `j>=n`, then `n<=j<=K`. Otherwise the degree-prefix lemma above, with next degree `D_j`, gives

    H >= j-j(j-1)/(2D_j),
    D_j <= j(j-1)/[2(j-H)]
        <= [(5H/3)+1](5H/3)/[2(2H/3)]
        = D.

Hence every vertex of degree above `D` is among the first `j<=K` positions. The second part of (2) follows immediately from the displayed formulas.

## 3. Effective hubs and retained mass

Let `A={v:d_v>D}`, `B=V\A`, and `k=|A|<=K`. Start with an optimal fractional matching and zero its weights on edges meeting `A`. The retained feasible fractional matching has mass

    P >= F-k >= F-K.                                  (3)

This follows by summing matching capacities over `A`; each removed edge is counted at least once. Suppose `P>0`. Write `ell_v` for the retained load on `v in B`, and `y` for the full original harmonic contribution of `E(B)`. Thus `0<=ell_v<=1`, `sum_B ell_v=2P`, `y>0`, and

    e(B) <= Dy.

Define the effective hub count

    w=sum_{u in A}min{1,d_u/(2P)}.

The reciprocal factor in weighted Cauchy satisfies

    T=(1/2)sum_{v in B}ell_v d_v <= e(B)+Pw.

The internal-neighbor term is at most `e(B)`. A fixed `u in A` contributes at most `(1/2)min{d_u,2P}` to the remaining degree sum. Weighted Cauchy and the retained edge weights being at most one now imply

    P^2 <= yT <= Dy^2+Pwy,
    w >= P/y-Dy/P.                                    (4)

No induced-subgraph degrees have replaced original degrees in this argument.

## 4. A multiplicative hub charge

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

## 5. The finite envelope and all boundary cases

If `F>=10H+6`, then `F-K>=4D`, because

    K+4D=10H+6.

Thus (3) ensures the assumptions `P>=4D>0` used above. From (3) and (6),

    8F <= H^2+8K+4Q+20D
        = H^2+(185/3)H+33,

This is the finite envelope `8F <= H^2+(185/3)H+33`. Since `33<(185/6)^2`, its right side is at most `(H+185/6)^2`.

If `F<10H+6`, then

    8F < 80H+48 < (H+21)^2,

where the second strict inequality follows from

    (H+21)^2-(80H+48)=(H-19)^2+32>0.

Since `21<185/6`, this case also gives the announced universal constant. This split covers `P=0` and every case in which the assumptions used to divide by `P,y` were not established. The edgeless case was handled before defining the partition. No finite numerical check is used in the proof.

Via the known inequality `r<=2F` for adjacency rank, the same result gives `H>=2sqrt(r)-185/6`. This is a consequence of the established bridge, not a new rank-to-matching claim.

## 6. Sharpness and rank

Take even b tending to infinity and a=4b^2. Start with K_(a,b), add a perfect matching inside its a-side, and leave its b-side independent. This is the published join construction of Bıyıkoğlu, [MATCH 96 (2026), 1097-1099](https://match.pmf.kg.ac.rs/electronic_versions/Match96/n3/match96n3_1097-1099.pdf). Direct edge counting gives

    H=a/[2(b+1)]+2ab/(a+b+1)=4b+O(1).

It has a perfect matching: use cross edges for b vertices chosen as b/2 matching pairs, then use the remaining a-side pairs. Therefore F=(a+b)/2=2b^2+b/2, proving H/sqrt(F)->2sqrt(2). In particular the exponent 1/2 and its asymptotic coefficient are both optimal, even for connected graphs with perfect matchings.

The published rank bridge r<=2F has a self-contained certificate in [CONSTANT-ONE.md](CONSTANT-ONE.md). The proof above also applies to any feasible fractional mass, including r/2, giving the rank consequence with an absolute error constant. Add perfect matchings inside both parts of the same K_(a,b). The [block inverse](STRONGER-RESULT.md) gives r=a+b, while

    H=a/[2(b+1)]+b/[2(a+1)]+2ab/(a+b+2)=4b+O(1).

Hence H/sqrt(r)->2. This construction pattern is also prior art; the parameter choice demonstrates sharpness of the stated bound.

## 7. Exact lower obstruction and a sharp restricted family

Use a matching core of even size a=4b², a b-clique joined completely to that core, and one private leaf per hub. The core edges plus the hub-leaf edges form a perfect matching, so F=(a+2b)/2. Direct edge counting gives

    H=a/[2(b+1)]+2ab/(a+2b+1)
       +b(b-1)/[2(a+b)]+2b/(a+b+1)
     =4b-23/8+O(1/b).

Since sqrt(8F)=4b+1+O(1/b), the deficit tends to 31/8. The adjacency matrix has full rank: leaf equations kill hub coordinates in a kernel vector, the invertible matching core kills core coordinates, and hub equations kill the leaves. Thus r=a+2b=2F and the rank deficit has the same limit.

The universal optimal additive constant is consequently between **31/8 and 185/6**, for either fractional matching or rank. It is not determined here. The independently reviewed [family extension](research/overnight-harmonic-family-extension.md) proves 31/8 is exactly optimal within the specified family with even a≥b+1, arbitrary hub graph and arbitrary independent satellites adjacent only to hubs. This is not a reduction of all graphs to that family.

The [68-vertex certificate](data/harmonic-witness-verification.json) separately disproves error 3 using an exact edge list and matching, checked by two independent exact procedures. The [source supplement](research/overnight-harmonic-finite-envelope.md) and its [review](research/overnight-harmonic-finite-envelope-review.md) preserve the improved finite proof; the earlier 285 proof remains in its historical report.

## 8. A broader conditional degree criterion

The [weighted matching route](research/overnight-harmonic-universal-route.md), with an [independent audit](research/overnight-harmonic-universal-route-review.md), proves the sharp bound H>sqrt(8F)−31/8 when there is a set A of b≥3 vertices, every original degree in A is at least 4b², and the maximum internal degree of G−A is at most b². Core edges and neighborhoods into A may be arbitrary. The proof retains both used and unused fractions of core-edge contributions; unused weight pays for surplus internal edges.

The private-leaf sequence satisfies this criterion, so 31/8 is exactly best possible within this degree-defined class. No proof that every potential extremal graph admits such a set is supplied. The all-graph bound and optimal-constant interval above remain unchanged.

## 9. A preliminary universal asymptotic additive bound

The [greedy degree argument](research/overnight-harmonic-degree-dichotomy.md), with an [independent audit](research/overnight-harmonic-degree-dichotomy-review.md), proves uniformly over all finite simple graphs that

    limsup_(F→infinity) [sqrt(8F)−H] <=13/2.

Equivalently, for every epsilon>0 all graphs with sufficiently large F satisfy H≥sqrt(8F)−13/2−epsilon. The corresponding rank deficit has the same upper limit bound as r→infinity, because r≤2F. The exact private-leaf sequence gives a lower limit obstruction of 31/8. This preliminary proof places the asymptotic additive errors in [31/8,13/2]; the next section determines them.

The algorithm selects a vertex of current maximum degree until its selected count b≥5 and the remaining internal maximum degree is at most b²−4b. For b≥100, the selected original degrees are at least L=b²−6b+6; the used/unused fractional-weight split and external charge give

    H >= alpha_b F+2b−K_b−b alpha_b,
    alpha_b=1/(b+1)−4b/L²,
    K_b=(7b²−3b)/(2L).

Completing a square bounds the deficit by 2/alpha_b−2b+K_b+b alpha_b, which tends to 13/2. If b stays bounded, the bounded original degrees in the complement instead make H grow linearly with F. The source proves the uniform combination of these branches, including zero retained matching mass.

This preliminary argument does not establish a finite universal error of 13/2 or 7, and does not change the finite all-graph interval [31/8,185/6]. The source retains this preliminary proof and the rank consequence; the current paper uses the stronger finite proof below. [Source comparison](research/overnight-weighted-harmonic-source-comparison.md) treats the underlying inequalities as classical and keeps priority unconfirmed.

## 10. The sharp universal asymptotic error is 31/8

The [effective cross-volume proof](research/overnight-harmonic-effective-cross-volume.md) and [independent audit](research/overnight-harmonic-effective-cross-volume-review.md) establish

    limsup_(F→infinity) [sqrt(8F)−H] <=31/8,
    limsup_(r→infinity) [2sqrt(r)−H] <=31/8.

Both constants are exactly best possible, by the connected private-leaf sequence with full adjacency rank. The theorem holds uniformly over all finite simple graphs as the respective parameter grows, with no degree-class restriction. This does not assert the finite all-graph inequality with the same constant.

The new step is stability of the preceding greedy selection. Along any sequence with nonnegative deficit, its exact certificate forces F/b²→2 and retained mass P/b²→2. Keeping the actual weighted cross volume w in the used/unused split then forces w/b→1 and surplus internal edges E=o(b³). Almost every selected vertex consequently has original degree at least (1−o(1))4b². The remaining o(b) vertices retain the greedy lower bound of order b², so all their reciprocal and internal-edge losses are negligible. This reduces the total external loss to 7/8+o(1); the core contribution and AM–GM give the sharp 31/8 bound.

The source explicitly checks boundedness before taking subsequences, zero-denominator limits, the order of the fixed tolerance and graph limits, exceptional incident edges, and the uniform contradiction quantifier. A [manuscript artifact audit](research/overnight-manuscript-sharp-review.md) checks the integrated proof separately.

The exact finite universal constant remains in [31/8,185/6]. No effective rate, extremal classification, historical novelty or external human acceptance follows from this asymptotic theorem alone. The next section gives the separately proved finite extension.

## 11. Exact eventual finite bound and bounded-mass compression

The [finite frontier proof](research/overnight-harmonic-finite-frontier.md), with [first](research/overnight-harmonic-finite-frontier-review.md) and [second](research/overnight-harmonic-finite-second-review.md) independent audits, proves

    H > sqrt(8F) - 31/8,    F >= 7,777,636.

The original frontier proof gave the sufficient threshold 16*10000^4. The [threshold improvement](research/overnight-harmonic-threshold-improvement.md), with [independent audit](research/overnight-harmonic-threshold-improvement-review.md), first lowered it to 900 million through a wider finite stability region. The [small-hub refinement](research/overnight-harmonic-small-hub-frontier.md), with [audit](research/overnight-harmonic-small-hub-frontier-review.md), first reduced the threshold to 44,180,100 using a terminal count of at least 51. The [changed stopping schedule](research/overnight-harmonic-stopping-schedule.md), with [audit](research/overnight-harmonic-stopping-schedule-review.md), proves the displayed threshold. It stops at internal maximum degree b²−6b, uses a minimum selected original degree b²−8b+8, and cancels both defects at b≥35. The remaining branch has original degree cap 986. Consequently H>2sqrt(r)−31/8 whenever r≥15,555,272. The current paper includes this complete finite proof in place of the redundant preliminary asymptotic arguments. This uses r≤2F and the fractional-matching threshold. The proof quantifies weighted stability and shows that the finite lower certificate increases with both defect variables. Its last scalar comparison has a strictly positive completed square; it does not infer a finite statement from a limiting inequality. The intermediate [quantitative stability proof](research/overnight-harmonic-quantitative-stability.md) and [audit](research/overnight-harmonic-quantitative-stability-review.md) remain as derivation evidence.

For fixed q=2F≥1, the separately [proved compression](research/overnight-harmonic-bounded-mass.md), with [audit](research/overnight-harmonic-bounded-mass-review.md), gives an induced graph with the same F, no larger H, and at most

    B(q)=q+3q(q+1)[16q(q+1)]^q

vertices. It protects an optimal half-integral matching support and averages exact harmonic changes when deleting unprotected vertices. This establishes the existence of a suitable deletion, without assuming general deletion monotonicity. Together with the threshold theorem, any counterexample to the finite universal 31/8 conjecture has a representative on at most B(15,555,272) vertices. That number is far beyond practical enumeration. No such enumeration has been performed, and the finite universal conjecture remains open here. The elementary regime F≤5/2 also satisfies the bound strictly.

Historical priority remains unconfirmed. A [new source comparison](research/overnight-sharp-harmonic-priority.md) distinguishes the sharp additive theorem from the inspected leading-order and degree-based results, and records two specific unread theorem bodies.

## 12. Regular and nonregular cores: extensions and exact barriers

The [regular-component envelope](research/overnight-harmonic-compressed-envelope.md), with [audit](research/overnight-harmonic-compressed-envelope-review.md), proves the strict finite 31/8 bound when a core of a vertices is a disjoint union of positive-degree regular components, all completely joined to b hubs, with arbitrary hub edges and independent hub-only satellites, provided a≥b+K, where K is the largest internal core degree. Odd cycles and mixed regular degrees are allowed. The proof lowers regular degree parameters to a virtual degree-one envelope while holding hub degrees fixed; no graph realization of the intermediate values is assumed.

The [nonregular-core certificate](research/overnight-harmonic-nonregular-envelope.md), with [audit](research/overnight-harmonic-nonregular-envelope-review.md), handles arbitrary fractional-perfect cores under an explicit surplus criterion. Write P=a/2, E=m_core−P, s=E/P and A_i=D_i+b+1, where D_i are original hub degrees. Then

    H >= Phi_1 + E Lambda(s),
    Lambda(s)=1/(b+K)-1/[(b+1)(b+1+s)]
                           -4 sum_i 1/[A_i(A_i+s)].

Here Phi_1 is the explicit virtual degree-one envelope in the source. If a≥b+1 and Lambda(s)≥0, the strict 31/8 bound follows. A concrete sufficient subclass is K≤b² and a≥2b²+b−1. The known sharp sequence lies in these enlarged classes.

These are structured-class results. Exact protected-matching examples show that deleting unsupported core edges, completing a satellite neighborhood, or imposing only a≥b+K on a nonregular core can invalidate the needed envelope. None is a counterexample to the 31/8 inequality itself; the source and audit identify exactly which comparison fails. Compression alone does not supply a universal reduction to these classes.

## 13. Two precise limits of structural reduction

The [cover-rigidity analysis](research/overnight-harmonic-cover-frontier.md), with [independent audit](research/overnight-harmonic-cover-frontier-review.md), shows that optimizing an optimal half-integral cover cannot always expose its hidden high-degree core vertices. In the specified nonregular family, every optimal cover keeps them at one-half; forcing one or both to one costs exactly one-half or one in the cover objective. This blocks that unpaid repartition, not the harmonic inequality.

The [false-twin compression obstruction](research/overnight-harmonic-local-compression.md), with [audit](research/overnight-harmonic-local-compression-review.md), is stronger than a single failed deletion. A five-hub family with protected length-two arms and identical degree-five twins has the property that **every proper induced subgraph preserving F has larger H**, even after changing the protected optimum. A concrete instance has F=170 and its only proper same-F reduction raises H by exactly 29/77572. An unbounded version rules out unconditional induced compression to 2F+o(F) vertices with no increase in H. It does not contradict the existing much larger finite compression bound. These graphs are far from sharp for the 31/8 inequality; they do not refute it or exclude a reduction with additional low-deficit hypotheses.

## Evidence and open limits

- [Degree-prefix derivation](research/overnight-harmonic-next.md) and [independent review](research/overnight-harmonic-review.md).
- [Sharp-constant derivation](research/overnight-harmonic-constants.md) and [independent adversarial audit](research/overnight-harmonic-constants-review.md). The audit also supplies the deliberately loose explicit error constant 1024.
- [Absolute-error proof](research/overnight-harmonic-remainder.md) and [independent review](research/overnight-harmonic-remainder-review.md).
- [Literature comparison](research/overnight-harmonic-literature.md), [sharp-coefficient audit](research/overnight-harmonic-sharp-literature.md), and [generic-framework check](research/overnight-harmonic-framework.md). The last excludes direct matching-parameter substitution, while broader priority remains unresolved.

Maximum matching, maximum fractional matching, and minimum maximal matching are distinct parameters. The cited construction paper concerns the last one; the lower bounds proved here concern maximum fractional matching. No claim that the lower bounds were previously unknown follows from this distinction or from a search miss.


## 14. A safe local reduction through degree four

The [protected-twin deletion theorem](research/overnight-harmonic-low-deficit-twins.md), with [independent audit](research/overnight-harmonic-low-deficit-twins-review.md), gives a positive counterpart to the degree-five obstruction. Fix an optimal fractional matching whose support W has size 2F, hence is saturated. Suppose at least k+1 vertices outside W have the same open neighborhood of size k and form an independent set. If 0≤k≤4, some vertex outside W can be deleted with the same F and no increase in recomputed H. The decrease is strict for k≥1; for k=0 an isolated twin suffices.

The proof first deletes an unprotected leaf if one exists. Otherwise every leaf is saturated, so matching capacity permits at most one leaf at any neighbor. The exact deletion formula then charges all increases to neighbors of degree below k, and explicit bounds on this boundary suffice for k≤4. The deleting vertex need not itself belong to the twin group. No global deficit condition is required for this theorem.

For k≥5, neither H≤sqrt(8F) nor H≤sqrt(8F)−3 has been shown to guarantee such a deletion. The earlier unbounded obstruction has enough unprotected degree-five twins to meet the module-size condition, but is far from these low-deficit classes. Its smallest finite witness alone is not that module-size example. No all-mass 31/8 theorem or practical compressed enumeration follows.


The [degree-five refinement](research/overnight-harmonic-degree-five-boundary.md), with [independent audit](research/overnight-harmonic-degree-five-boundary-review.md), makes failure more restrictive. With no unprotected leaf, a failed twin deletion forces some common neighbor to have original degree at least 34 and more than half its neighbors of degree two. Thus a strict deletion is safe if every common neighbor has degree at most 33, or if each has at most half degree-two neighbors. A disjoint original-edge payment tracks the protected boundary's escaping matching mass and its actual partner-degree moment. Neither global low-deficit promise has been proved to force these sufficient conditions; the unresolved moment is retained explicitly.


## 15. Residual harmonic payment with recomputation charged

The [residual certificate](research/overnight-harmonic-residual-boundary.md), with [independent audit](research/overnight-harmonic-residual-boundary-review.md), reserves an edge set P and restricts the same original fractional matching to its complement Q. Its exact identity is H(G)=H_P(original)+H((V,Q))−I_P, where I_P sums every one- and two-endpoint degree-change cost. If retained mass f≥7,777,636, the existing eventual theorem gives H(G)>H_P(original)+sqrt(8f)−31/8−I_P. Reserved edges are used once.

For the incident edges of a comparison vertex s, the lost matching mass is at most one. If F≥7,777,637, d(s)≥34, more than half its neighbors have degree two, and the exact surviving-edge inflation I_s≤1/18, then H(G)>sqrt(8F)−3. The inflation condition has not been proved from a global low deficit. This is a conditional exclusion, with the residual-mass threshold and actual recomputation cost retained, rather than a safe-deletion theorem or an all-mass 31/8 result.
