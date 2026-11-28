# Harmonic constants: a sharp general asymptotic coefficient

Date: 28 November 2026. This bounded symbolic branch starts from the degree-prefix theorem in `overnight-harmonic-next.md` (SHA-256 `dbad06a3b22e27bd3a0a3bacdff61bc3244621b5e502450d046e03fc3536e5e0`) and its independent review. Only this report was written. No numerical process, enumeration, random seed, new literature search, core edit, spawning, or publication was used.

## Outcome and status

The argument below closes the asymptotic coefficient gap mathematically, subject to a fresh independent check:

    H >= (2sqrt(2)-o(1)) sqrt(F)  as F->infinity,

where `H` is the ordinary harmonic index and `F` the fractional matching number. More quantitatively the proof gives a universal estimate

    H >= 2sqrt(2) sqrt(F) - O(F^(1/4)).

The known join family already attains `H/sqrt(F)->2sqrt(2)`, so this leading coefficient is optimal over all finite simple graphs. The graph construction is published prior art. Neither originality of this lower-bound proof nor publication priority is established here. This is a new proof candidate for independent review, not an external referee verdict or formal verification.

The finite uniform coefficient is a different question: `K2` has `H=F=1`, so the asymptotic coefficient cannot hold without an error term on all graphs.

## 1. What the direct prefix optimization cannot do alone

The previous estimate is

    F <= D(H-k)+k(k+1)/2,

with `D` the boundary degree of a top-degree prefix of size `k`. Choosing `k=ceil(H)` eliminates the uncontrolled positive dependence on `D`, but yields only the asymptotic lower coefficient `sqrt(2)`. Choosing a smaller `k` leaves a positive term involving `D`, which can be arbitrarily large in a hub graph. Choosing a larger `k` without further information gives a weaker triangular term.

The internal-edge deficit `1/D` also cannot simply be reduced pointwise: an internal edge whose endpoints both have degree `D` attains that deficit exactly. Any coefficient improvement must use more global degree information, rather than changing this local inequality by fiat.

The useful extra fact is that very high-degree vertices have harmonic cost approaching two each when almost all their neighbors have much smaller degree. A three-way degree partition makes that statement quantitative, while controlling the matching mass and the medium-degree volume.

## 2. There are at most O(H) vertices of degree above 3H

Remove isolated vertices. A nonempty graph has `H>=1`, by the previous report's self-contained estimate `H>=2m/(m+1)`.

Put `k=ceil(2H)`. If `k>=n`, the number of vertices is at most `k<=2H+1<=3H`, so the claim is immediate. Otherwise use the previous charging lemma for the first `k` vertices, whose boundary degree is `D=d_(k+1)>0`:

    H >= k-k(k-1)/(2D).

Since `k-H>=H>0`,

    D <= k(k-1)/[2(k-H)]
      <= (2H+1)(2H)/(2H)
      = 2H+1 <= 3H.

Therefore every vertex of degree strictly greater than `3H` belongs to the first `k` positions. In all cases,

    |{v:d(v)>3H}| <= 3H.                              (1)

The bound uses original graph degrees and holds regardless of the matching.

## 3. Three degree scales and a retained matching

Assume for the moment that

    H>=36,    F>3H.

Partition the original vertices into

    B={v:d(v)<=3H},
    M={v:3H<d(v)<=H^(3/2)},
    A={v:d(v)>H^(3/2)},       h=|A|.

The threshold order is valid because `H>=36`. By (1),

    |A|+|M| <= 3H.

Start with an optimal fractional matching and zero its weights on all edges touching `A union M`. As in the earlier partition lemma, at most `|A|+|M|` mass is lost. The retained feasible matching lies wholly in `B` and has mass

    P >= F-3H > 0.                                    (2)

Let `H_B` be the harmonic contribution of the original graph's edges wholly in `B`, using original degrees. Since these endpoint degrees are at most `3H`,

    e(B) <= 3H H_B <= 3H^2.                           (3)

Write `ell_v` for the retained fractional load at a vertex of `B`; then `0<=ell_v<=1` and `sum_B ell_v=2P`. The reciprocal harmonic factor in weighted Cauchy is

    T_B = sum_{uv in E(B)} z_uv (d(u)+d(v))/2
        = (1/2) sum_{v in B} ell_v d(v).

Split each original degree into neighbors in `B`, `M`, and `A`:

- The `B`-neighbor contribution is at most `e(B)` by `ell_v<=1`.
- The `M`-neighbor contribution is at most half the total degree volume of `M`, hence at most `(3/2)H^(5/2)`.
- Each vertex of `B` has at most `h` neighbors in `A`, so their contribution is at most `hP`.

Consequently,

    T_B <= hP+K,
    K=3H^2+(3/2)H^(5/2).                             (4)

All degrees remain original degrees. The graph itself is not modified; only fractional edge weights are removed.

Weighted Cauchy, and the fact that the retained weighted harmonic sum is at most `H_B`, give

    P^2 <= H_B T_B <= H_B(hP+K).

Dividing by `P` and using (2), `H_B<=H`, yields the exact bound

    h H_B >= F-3H-HK/(F-3H).                          (5)

Indeed `P-H_B K/P >= P-HK/P >= (F-3H)-HK/(F-3H)`. No positive leading term is discarded without controlling its error.

## 4. Heavy vertices cost almost two each

For `u in A`, at most `3H` neighbors lie outside `B`, by (1). Thus at least `d(u)-3H` of its neighbors lie in `B`. Each such cross edge contributes at least `2/(d(u)+3H)` to the original harmonic index. The sum of its `A`-to-`B` contributions is therefore at least

    2[d(u)-3H]/[d(u)+3H]
      =2-12H/[d(u)+3H]
      >=2-12/sqrt(H).

These cross edges are counted once, and are disjoint from the edges contributing to `H_B`. Set

    a_H=2-12/sqrt(H) >= 0.

Then

    H >= a_H h+H_B,
    H^2 >= 4a_H h H_B.                               (6)

Combining (5) and (6) proves the following finite inequality whenever `H>=36` and `F>3H`:

    H^2 >= 4(2-12/sqrt(H))
                [F-3H-H(3H^2+(3/2)H^(5/2))/(F-3H)].  (7)

It remains valid when the bracket on the right is negative; then it is simply uninformative. No assumption about positive bracket is needed to state (7), because its outside multiplier is nonnegative.

## 5. Extract the sharp general asymptotics

Take any sequence with `F->infinity`. Graphs with `H>=3sqrt(F)` already satisfy a stronger leading lower bound than required. It is enough to analyze the remaining subsequence, where `H<3sqrt(F)` and in particular `H=O(sqrt(F))`.

The already proved ceiling bound gives `H>=sqrt(F/3)`, so on such a subsequence

    H=Theta(sqrt(F)),    H->infinity,    F>3H eventually.

In (7),

    a_H=2-O(F^(-1/4)),
    K=O(F^(5/4)),
    HK/(F-3H)=O(F^(3/4)).

All constants are uniform once an upper bound on `H/sqrt(F)` is fixed. Thus

    H^2 >= 8F-O(F^(3/4)),
    H >= 2sqrt(2)sqrt(F)-O(F^(1/4)).                  (8)

To make the last big-O universal rather than subsequence-dependent, split all graphs into `H>=3sqrt(F)`, where the desired lower bound is already stronger than needed, and `H<3sqrt(F)`, where the preceding constants can be chosen uniformly. Bounded small `F` can be absorbed by increasing the absolute error constant. This proves the stated general asymptotic lower coefficient.

The proof uses the previous coarse bound only to establish a comparison scale. It does not assume the sharp coefficient it derives.

## 6. Sharpness and rank consequence

The published join family from the preceding report has a matched side of size `a=4b^2`, an independent side of positive even size `b`, and every cross edge. Its original harmonic index and exact fractional matching mass are

    H=a/[2(b+1)]+2ab/(a+b+1)=4b+O(1),
    F=(a+b)/2=2b^2+b/2.

Hence `H/sqrt(F)->2sqrt(2)`. This proves optimality of the general asymptotic coefficient established in (8), even among connected graphs with perfect matchings. The construction's prior attribution is unchanged; this branch claims no construction novelty.

The analytical argument works for any feasible fractional matching mass, not only its maximum. Taking the known rank certificate of mass `r/2` gives

    H >= (2-o(1))sqrt(r)  as r->infinity,

or equivalently `r<=(1/4+o(1))H^2` in this limiting sense. The both-parts-matched family with `a=4b^2` has `r=a+b~4b^2` and

    H=a/[2(b+1)]+b/[2(a+1)]+2ab/(a+b+2)=4b+O(1),

so `H/sqrt(r)->2`. It is connected and nonsingular, proving the sharpness of this rank leading coefficient as well. These asymptotic statements do not replace the earlier uniform finite bounds.

## Review gate and limits

The lead was sent the derivation before this report was finalized, with a request for adversarial checking. The new steps requiring independent scrutiny are the `3H` high-degree count, the medium-volume bound, and the conversion from (5)-(6) to a uniform asymptotic statement. Every estimate is displayed so that a reviewer can reject it precisely if it is wrong.

No fresh literature search was performed in this branch, so neither this asymptotic statement nor the degree-scale proof is claimed to be absent from the literature. External human review, proof-assistant verification, and publication suitability remain separate gates.
