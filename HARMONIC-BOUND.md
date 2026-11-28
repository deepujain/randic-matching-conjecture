# Harmonic index and fractional matchings

Let G be a finite simple undirected graph, with original degrees d(v), harmonic index

    H = sum_(uv in E) 2/[d(u)+d(v)],

maximum fractional matching mass F, and real adjacency rank r. The ordinary harmonic index here is different from the Randić index R. This note establishes

    F <= ceil(H)[ceil(H)+1]/2,
    H >= 2sqrt(2) sqrt(F) - O(F^(1/4)).

The second statement means that one absolute error constant works for every graph. Its leading coefficient 2sqrt(2) is optimal as F tends to infinity. Consequently

    H >= 2sqrt(r) - O(r^(1/4)),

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

## 3. Retain matching mass on low-degree vertices

Assume H>=36 and F>3H. Use three classes, retaining original degrees throughout:

    B: d<=3H,       M: 3H<d<=H^(3/2),       A: d>H^(3/2).

Write h=|A|. The last two classes together have at most 3H vertices. Zero the fractional matching weights on edges touching them. The retained mass P satisfies P>=F-3H>0, and its support lies within B. The graph itself is unchanged.

Let H_B be the harmonic contribution of all edges within B. Their harmonic weights are at least 1/(3H), giving e(B)<=3H H_B<=3H^2. If ell_v is the retained load at v, then ell_v<=1 and sum_B ell_v=2P. Hence

    T_B := (1/2) sum_B ell_v d(v)
         <= hP + 3H^2 + (3/2)H^(5/2) = hP+K.         (3)

The three contributions in (3) come from neighbors in A, B, and M respectively: a B vertex has at most h neighbors in A; B edges contribute at most e(B); and M has at most 3H vertices, each of degree at most H^(3/2).

Weighted Cauchy on the retained matching gives P^2<=H_B T_B. Thus

    h H_B >= P-H_B K/P
           >= F-3H-HK/(F-3H).                        (4)

## 4. Heavy vertices cost almost two each

A vertex u in A has at most 3H neighbors outside B. Its harmonic contribution on edges to B is at least

    2[d(u)-3H]/[d(u)+3H] >= 2-12/sqrt(H) = a_H >= 0.

These edges are disjoint from those contributing to H_B, and each cross edge is counted once. Therefore H>=a_H h+H_B and H^2>=4a_H h H_B. Combining with (4) yields the explicit finite inequality

    H^2 >= 4(2-12/sqrt(H))
             [F-3H-H(3H^2+(3/2)H^(5/2))/(F-3H)],     (5)

valid for H>=36 and F>3H. A negative bracket is allowed; it simply gives no useful lower bound.

If H>=3sqrt(F), the desired asymptotic estimate already holds. Otherwise the coarse bound and this upper comparison give H=Theta(sqrt(F)). In (5), uniformly over this remaining class,

    a_H=2-O(F^(-1/4)),     HK/(F-3H)=O(F^(3/4)).

It follows that H^2>=8F-O(F^(3/4)), hence H>=2sqrt(2)sqrt(F)-O(F^(1/4)). Bounded small F can be absorbed in the absolute error constant. No finite computation is used in this universal proof.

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
- [Literature comparison](research/overnight-harmonic-literature.md), including an explicit unresolved generic-framework overlap check.

Maximum matching, maximum fractional matching, and minimum maximal matching are distinct parameters. The cited construction paper concerns the last one; the lower bounds proved here concern maximum fractional matching. No claim that the lower bounds were previously unknown follows from this distinction or from a search miss.
