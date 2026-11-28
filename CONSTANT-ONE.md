# A constant-one bound for fractional matchings

For a finite simple undirected graph, let R be its ordinary Randić index, F its maximum fractional matching mass, ν its matching number, and r its real adjacency rank. Then

    R >= F^(2/3) >= ν^(2/3),       r <= 2 R^(3/2).

The multiplicative constants one and two are best possible uniformly over all graphs, attained by K₂. The exponent 3/2 is necessary by the families in STRONGER-RESULT.md. This is a new mathematical checkpoint in this repository, not a claim of publication priority. It proves the suggested constant one in the inspected 2024 matching conjecture, without asserting that no one proved it earlier.

The lead's complementary-weight argument was checked independently by three delegate roles. Those checks are not external human review or proof-assistant verification. Exact finite diagnostics are separate from this analytical proof.

## Classical inputs and conventions

Remove isolated vertices. In a nonempty graph the remaining order n is at least two, m>=1, and F>=1. A fractional matching assigns z_e in [0,1] with incident sum at most one at each vertex. Summing these constraints gives 2F<=n. All degrees below are original graph degrees.

We use the classical bound R>=sqrt(n−1) for graphs without isolated vertices, due to Bollobás and Erdős; see Favaron, Mahéo and Saclé, MATCH 47 (2003), [Theorem 4.1(1), printed p.19](https://match.pmf.kg.ac.rs/electronic_versions/Match47/match47_7-23.pdf). This input is not a contribution here.

The cited survey uses a connected-graph convention. For completeness the extension follows by additivity: if the k nontrivial components have orders n_i>=2, then R>=Σsqrt(n_i−1), whose square is at least Σ(n_i−1)+2 binomial(k,2)>=n−1. Thus disconnected graphs without isolates satisfy the same premise.

Write ρ for adjacency spectral radius and S=Σ_edges sqrt(d_u d_v). For x_v=sqrt(d_v), Rayleigh gives S<=mρ. Edgewise Cauchy gives m²<=RS, and ρ²<=tr(A²)=2m. Thus

    S <= m sqrt(2m),       R >= sqrt(m/2).

These are classical spectral ingredients, included to specify exactly what is needed.

## 1. Split the edge weights

Choose an optimal fractional matching z. Put T=Σ_edges z_uv sqrt(d_u d_v). AM-GM and feasibility imply

    0 < T <= (1/2) Σ_v d_v Σ_(e incident to v) z_e <= m.

Split R as Σz_e/sqrt(d_u d_v) + Σ(1−z_e)/sqrt(d_u d_v). Apply weighted Cauchy separately to the two parts:

    R >= F²/T + (m−F)²/(S−T).                       (1)

If m=F, all z_e=1, so every edge is isolated from every other edge; R=m=F>=F^(2/3). Otherwise m>F and S−T>0, so (1) has positive denominators.

If m>2F², the classical spectral bound gives R>=sqrt(m/2)>F>=F^(2/3). It remains to consider F<m<=2F².

Replace S by C=m sqrt(2m) in (1), making the right side smaller. The function

    g(T)=F²/T + (m−F)²/(C−T)

decreases until T=FC/m=F sqrt(2m). Because m<=2F², this point is at least m. Therefore for 0<T<=m,

    R >= B(F,m) := F²/m + (m−F)²/[m(sqrt(2m)−1)].  (2)

This constrained minimization is essential. Applying (2) when m>2F² would not follow from the argument.

## 2. Small fractional matching mass

For 1<=F<=3, the classical order bound gives R>=sqrt(n−1)>=sqrt(2F−1). The function 2F−1−F^(4/3) is concave on this interval. Its endpoint values are zero and 5−3^(4/3)>0, the latter because 3⁴=81<125=5³. Hence R>=F^(2/3).

## 3. Large fractional matching mass

Assume F>=3 and the remaining regime F<m<=2F². Put

    t=F^(1/3),    x=sqrt(2m),    u=x/t²,
    c=4/t−2/t²,   Q(u)=u³−2u²−cu+4.

Clearing positive denominators in (2) gives the exact identity

    B(F,m)−F^(2/3) = F² Q(u) / [2x(x−1)].          (3)

We have t>=cube_root(3)>10/7. Since 4/t−2/t² decreases for t>=1,

    c <= 91/50 < 11/6.

For every u>=0 the following exact sum-of-squares identity is positive:

    u³−2u²−(11/6)u+4
      = u(u−5/3)² + (4/3)(u−83/48)² + 23/1728 > 0.

Consequently Q(u)>0. Equations (2) and (3) prove R>F^(2/3) in this range. This completes the proof, including edgeless graphs separately.

## 4. Matching and rank consequences

An ordinary matching is a fractional matching, so ν<=F. The published bridge r<=2F (Chen and Guo 2022) follows self-containedly from a nonzero principal minor: a nonzero determinant permutation gives vertex-disjoint cycles, with weight one on two-cycles and one-half on longer cycles. Its total edge weight is r/2. See FRACTIONAL-BOUND.md for details. Therefore

    ν <= R^(3/2),        r <= 2F <= 2R^(3/2).

Both constants are attained by a single edge. This is uniform sharpness, not an asymptotically sharp leading coefficient for large matching number.

## 5. A stronger asymptotic lower bound

For m>F, weaken (1) independently using T<=m and S−T<=m sqrt(2m):

    R >= F²/m + (m−F)²/[m sqrt(2m)]
      >= F²/m + sqrt(m/2) − sqrt(2)F/sqrt(m).

The mixed bound F²<=Rm implies F/sqrt(m)<=sqrt(R). Minimizing F²/m+sqrt(m/2) over positive m gives (3/2)F^(2/3), so

    R + sqrt(2R) >= (3/2)F^(2/3),
    R >= 1 + (3/2)F^(2/3) − sqrt(1+3F^(2/3)).

For m=F the same inequality follows directly from R=F>=1. Thus the leading asymptotic coefficient is at least 3/2 for all graphs as F grows. This improves the pure constant-one estimate for sufficiently large F; no optimal asymptotic coefficient is claimed.

## Verification and limits

`python3 verify_constant_one.py --max-n 6` checks every labeled simple graph through six vertices with exact rational rank, integer bipartite-double-cover matching, and integer-square-root lower intervals for R. It also expands the sum-of-squares identity using exact fractions. The 33,868 finite checks do not prove the universal theorem; the argument above does.

The [overnight reports](research/OVERNIGHT-PLAN.md) retain independent reviews, false scalar shortcuts, and prior-art boundaries. No theorem here has been verified in a proof assistant. Novelty and publication significance require a separate assessment even if every displayed proof is valid.
