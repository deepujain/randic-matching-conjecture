# Harmonic index and fractional matchings

Let G be a finite simple undirected graph, with original degrees d(v), harmonic index

    H = sum_(uv in E) 2/[d(u)+d(v)],

maximum fractional matching mass F, and real adjacency rank r. The ordinary harmonic index here is different from the Randić index R. This note establishes

    F <= ceil(H)[ceil(H)+1]/2,
    H >= 2sqrt(2) sqrt(F) - 285.

The second statement has an explicit absolute error, valid for every graph. The constant 285 is conservative and is not claimed optimal. Its leading coefficient 2sqrt(2) is optimal as F tends to infinity. Consequently

    H >= 2sqrt(r) - 285,

with optimal leading coefficient two. These are asymptotic statements, not finite bounds without an error term. A single edge has H=F=1 and r=2.

The construction attaining the leading coefficient is published prior art. The lower-bound proof and literature comparisons are retained in the overnight reports. Publication priority remains unconfirmed; no external human referee or proof-assistant verification is claimed.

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

## 2. Few vertices have very large degree

Put k=ceil(2H). If k>=n, there are at most 3H vertices in total. Otherwise (1) and H>=H_A imply

    D <= k(k-1)/[2(k-H)] <= 2H+1 <= 3H.

Thus in every case at most 3H vertices have degree greater than 3H.

## 3. Retain matching mass and use effective hub weights

Let A={d>3H}, B=V\A, and k=|A|<=3H. Zero fractional matching weights on edges touching A. The retained mass P satisfies P>=F-3H and its support lies within B. The graph and all degrees are unchanged.

Let y be the full original harmonic contribution of edges within B. Their harmonic weights are at least 1/(3H), so e(B)<=3H y. For P>0, define

    w = sum_(u in A) min{1,d(u)/(2P)}.

If ell_v is the retained load at v, then ell_v<=1 and sum_B ell_v=2P. The reciprocal factor for weighted Cauchy obeys

    T=(1/2)sum_B ell_v d(v) <= e(B)+Pw.

The neighbors within B contribute at most e(B). Each u in A contributes at most half of min{d(u),2P}, since its adjacent retained loads total at most both its degree and the total load. Weighted Cauchy therefore gives

    P^2 <= y[e(B)+Pw],
    wy >= P-3H y^2/P.                                 (3)

## 4. Pay for every effective hub

A vertex of A with degree d has at most 3H neighbors outside B, so its cross-edge harmonic contribution is at least

    c(d)=2(d-3H)/(d+3H).

If 2P>=3H, then for d>=3H,

    c(d) >= 2min{1,d/(2P)}-6H/P.                       (4)

On [3H,2P], c(d)-d/P is concave, so its minimum is at an endpoint: the values are -3H/P and -12H/(2P+3H)>=-6H/P. Beyond 2P, monotonicity gives (4). Summing over at most 3H hubs, on cross edges disjoint from E(B), yields

    H >= y+2w-epsilon,        epsilon=18H^2/P.

Thus (H+epsilon)^2>=(y+2w)^2>=8wy. Using (3), y<=H and F<=P+3H, then expanding, proves

    8F <= H^2+60H^3/P+324H^4/P^2+24H,                 (5)

whenever P>0 and 2P>=3H. For nonempty graphs with F>=9H/2, replacing P in the denominators by F-3H gives a finite bound involving only F and H.

For the absolute error, only H<sqrt(8F) needs consideration. If H>=200, then P>=F-3H>H^2/8-3H>=(11/100)H^2, so (5) applies and

    8F <= H^2+(6264/11)H+3240000/121
        < H^2+570H+285^2 = (H+285)^2.

If H<200, the ceiling bound gives sqrt(8F)<2sqrt((H+1)(H+2))<2H+3, hence the deficit is less than 203. Edgeless graphs are immediate. This proves H>=sqrt(8F)-285 universally. No finite computation is used in the proof.

The earlier [three-scale argument](research/overnight-harmonic-constants.md) gave the same leading coefficient with a growing error. Effective weights account for intermediate degrees directly and replace that error by a constant.

## 5. Sharpness and rank

Take even b tending to infinity and a=4b^2. Start with K_(a,b), add a perfect matching inside its a-side, and leave its b-side independent. This is the published join construction of Bıyıkoğlu, [MATCH 96 (2026), 1097-1099](https://match.pmf.kg.ac.rs/electronic_versions/Match96/n3/match96n3_1097-1099.pdf). Direct edge counting gives

    H=a/[2(b+1)]+2ab/(a+b+1)=4b+O(1).

It has a perfect matching: use cross edges for b vertices chosen as b/2 matching pairs, then use the remaining a-side pairs. Therefore F=(a+b)/2=2b^2+b/2, proving H/sqrt(F)->2sqrt(2). In particular the exponent 1/2 and its asymptotic coefficient are both optimal, even for connected graphs with perfect matchings.

The published rank bridge r<=2F has a self-contained certificate in [CONSTANT-ONE.md](CONSTANT-ONE.md). The proof above also applies to any feasible fractional mass, including r/2, giving the rank consequence with an absolute error constant. Add perfect matchings inside both parts of the same K_(a,b). The [block inverse](STRONGER-RESULT.md) gives r=a+b, while

    H=a/[2(b+1)]+b/[2(a+1)]+2ab/(a+b+2)=4b+O(1).

Hence H/sqrt(r)->2. This construction pattern is also prior art; the parameter choice demonstrates sharpness of the stated bound.

## Evidence and open limits

- [Degree-prefix derivation](research/overnight-harmonic-next.md) and [independent review](research/overnight-harmonic-review.md).
- [Sharp-constant derivation](research/overnight-harmonic-constants.md) and [independent adversarial audit](research/overnight-harmonic-constants-review.md). The audit also supplies the deliberately loose explicit error constant 1024.
- [Absolute-error proof](research/overnight-harmonic-remainder.md) and [independent review](research/overnight-harmonic-remainder-review.md).
- [Literature comparison](research/overnight-harmonic-literature.md), [sharp-coefficient audit](research/overnight-harmonic-sharp-literature.md), and [generic-framework check](research/overnight-harmonic-framework.md). The last excludes direct matching-parameter substitution, while broader priority remains unresolved.

Maximum matching, maximum fractional matching, and minimum maximal matching are distinct parameters. The cited construction paper concerns the last one; the lower bounds proved here concern maximum fractional matching. No claim that the lower bounds were previously unknown follows from this distinction or from a search miss.
