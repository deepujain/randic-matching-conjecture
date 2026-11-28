# Independent audit of the bounded harmonic deficit

Reviewed source: `research/overnight-harmonic-remainder.md`.

Exact SHA-256:
`17f3fab5742dae75ffb28810ddbee96ffa8ea043e8d707ae3a5cc605ddd8dc62`.

Closed wording-only correction: the lead added "for nonempty graphs" to
the sentence introducing formula (10). I read back that sentence. The
accepted corrected source SHA-256 is
`f8e8591e16677023a7e48fcbd9f28d843604b8bc7b8a89c6e0219f22be7794c9`.
The minor scope item below is therefore resolved in the accepted source.

Outcome: **PASS for the universal theorem**

    H >= sqrt(8F) - 285

and its rank corollary, conditional only on the separately established
published bridge r <= 2F. The effective-weight derivation and the explicit
constant have been reconstructed independently below. No numerical
diagnostics, enumeration, search, or experimental budget were used. This is
an independent agent audit, not human peer review, formal verification, or
a literature-priority finding.

Minor scope clarification: finite denominator formula (10) should explicitly
say "for nonempty graphs with F >= 9H/2", equivalently adding H > 0. The
edgeless graph satisfies F >= 9H/2 but makes its written denominators zero.
This does not invalidate the universal theorem: Section 4 explicitly handles
the edgeless graph before invoking any such division. Main-paper integration
should retain the positive-denominator qualification.

## 1. Inputs and prefix-count reconstruction

I also read `overnight-harmonic-next.md`, rather than assuming its ceiling
and degree-prefix results from a summary. For a nonempty simple graph,
every edge uv has d_u + d_v <= m + 1, since the union of the two incident
edge sets has d_u + d_v - 1 members. Therefore

    H >= 2m/(m+1) >= 1.

For the k highest-degree vertices, with next degree D > 0, the endpoint
charging proof gives

    H >= k - k(k-1)/(2D).

Indeed, a cross edge supplies at least the charge 1/d_u of its higher-degree
prefix endpoint. For an internal prefix edge with d_u >= d_v, the deficit
relative to two endpoint charges is at most 1/d_v <= 1/D. Summed endpoint
charges equal k. Isolates can be removed first.

Taking k = ceil(2H), if k < n, gives

    D <= k(k-1)/[2(k-H)] <= 2H+1 <= 3H.

Here k-H >= H > 0, k <= 2H+1, and k-1 <= 2H. If k >= n there are at
most k <= 3H vertices in all. In both cases

    |{v : d_v > 3H}| <= 3H.

For the small-H finish, the same input proves
F <= ceil(H)(ceil(H)+1)/2 < (H+1)(H+2)/2, including the separate k >= n
case. Neither input estimate assumes connectedness or a fractional perfect
matching.

## 2. Retained matching and the reciprocal factor

Write A = {d_v > 3H}, B = V minus A, and k = |A|. Removing fractional
matching weights on edges meeting A loses at most k: summing capacities
over A counts every removed edge at least once. Hence

    P >= F-k >= F-3H.

This removes weights, not graph edges, so using original degrees throughout
is legitimate. The retained loads satisfy 0 <= ell_v <= 1 and
sum_B ell_v = 2P.

Let y be the original harmonic sum on E(B). Each edge in E(B) has harmonic
weight at least 1/(3H), since both its degrees are at most 3H. Thus
e(B) <= 3Hy. There is no reversal of this inequality.

For P > 0 set w = sum_{u in A} min(1,d_u/(2P)). The reciprocal factor for
weighted Cauchy is exactly

    T = sum_{uv in E(B)} z_uv(d_u+d_v)/2
      = (1/2) sum_{v in B} ell_v d_v.

Its B-neighbor part is at most e(B), using ell_v <= 1. For each u in A,
the remaining contribution is

    (1/2) sum_{v in N(u) cap B} ell_v
      <= (1/2) min(d_u,2P).

The two independent upper bounds use respectively the number of neighbors
and the total retained load. Summing proves T <= e(B)+Pw.

Cauchy on retained edge weights yields P^2 <= S T, where
S = sum z_uv 2/(d_u+d_v). Since each edge weight z_uv <= 1, S <= y.
All quantities are nonnegative. Consequently

    P^2 <= y(e(B)+Pw) <= 3H y^2 + Pwy,
    wy >= P - 3H y^2/P.                                (A)

The right side of (A) may be negative; the proof never assumes otherwise.

## 3. Effective hub cost and concavity

A hub of degree d has at least d-3H neighbors in B, all of degree at most
3H. Its cross contribution is therefore at least

    c(d) = 2(d-3H)/(d+3H) = 2 - 12H/(d+3H).

For 2P >= 3H and d in [3H,2P], define f(d) = c(d)-d/P. Direct
differentiation gives

    f''(d) = -24H/(d+3H)^3 < 0.

A concave function is bounded below on a closed interval by the smaller of
its endpoint values. These are

    f(3H) = -3H/P,
    f(2P) = -12H/(2P+3H) >= -6H/P.

Thus f(d) >= -6H/P throughout that interval. For d >= 2P, c(d) is
increasing, so c(d)-2 is at least its value at 2P, with the same bound.
This proves the source's inequality

    c(d) >= 2 min(1,d/(2P)) - 6H/P.

The single-point interval 2P = 3H is valid as well. No concavity is used
across the kink of the minimum function; the two ranges are handled
separately.

Cross edges from distinct A vertices are distinct and are disjoint from
E(B). Summation with k <= 3H therefore gives

    H + epsilon >= y + 2w,
    epsilon = 18H^2/P.

The omission of A-internal edges is safe because their harmonic
contribution is nonnegative.

## 4. Squaring, AM-GM, and expansion

Both sides of H+epsilon >= y+2w are nonnegative. Squaring preserves the
inequality. The elementary identity

    (y+2w)^2 - 8wy = (y-2w)^2 >= 0

has the required direction. Combining it with (A), then y <= H, gives

    (H+epsilon)^2 >= 8P - 24H y^2/P
                  >= 8P - 24H^3/P.

Adding 24H^3/P and expanding epsilon gives

    8P <= H^2 + 60H^3/P + 324H^4/P^2.

Finally F <= P+3H proves source formula (9),

    8F <= H^2 + 60H^3/P + 324H^4/P^2 + 24H.            (B)

The coefficients 60 and 324 are correct: the cross term in epsilon adds
36H^3/P, and the earlier Cauchy deficit adds 24H^3/P.

For nonempty graphs with F >= 9H/2, P >= F-3H >= 3H/2 > 0, so all
hypotheses hold. Replacing P in the positive denominator terms by F-3H
increases the right side, proving formula (10) with the nonempty qualifier.

## 5. Constant and boundary cases

Edgeless graphs have H=F=0. If H >= sqrt(8F), there is nothing to prove.
In the remaining case F > H^2/8:

- For H >= 200, P >= F-3H > H^2/8-3H >= (11/100)H^2. In particular
  P > 0 and 2P >= 3H, so (B) is applicable. It gives

      8F <= H^2 + (6000/11+24)H + 3240000/121
          < H^2 + 570H + 285^2
          = (H+285)^2.

  Both rational comparisons are correct. The comparison
  H^2/8-3H >= (11/100)H^2 is equality at H=200 and valid above it.

- For nonempty graphs with H < 200, the ceiling bound gives
  sqrt(8F) < 2sqrt((H+1)(H+2)) < 2H+3. The last strict inequality
  follows because (2H+3)^2 - 4(H+1)(H+2) = 1. Hence
  sqrt(8F)-H < H+3 < 203 < 285.

These cases cover P=0 and 2P<3H without ever dividing by P there:
neither occurs in the only branch that uses (B). Cases y=0 and w=0 cause
no division by those quantities. Isolates and disconnected components
introduce no additional conditions.

The rank corollary follows with the correct direction from r <= 2F:
sqrt(8F) >= 2sqrt(r), so H >= 2sqrt(r)-285.

## 6. Additive obstruction

For the attributed family with a=4b^2 matched vertices and b independent
hubs, with b even, the fractional perfect matching and exact harmonic
formula in the source are correct:

    F = 2b^2+b/2,
    H = 2b^2/(b+1) + 8b^3/(4b^2+b+1).

Polynomial expansion gives H=4b-5/2+O(1/b) and
sqrt(8F)=4b+1/2+O(1/b), so the deficit tends to 3. Therefore a universal
additive constant cannot be smaller than 3. The proof of constant 285
does not establish the candidate constant 3.

## Delivery conclusion

The proof can be integrated while preserving its positive-denominator
conditions. The minor explicit nonempty qualifier on formula (10) has been
added and read back. The universal theorem and constant pass this
exact-source audit.
No search for literature equivalents was performed in this assignment;
mathematical soundness does not establish novelty.
