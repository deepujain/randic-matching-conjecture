# Next asymptotic branch: a sharp constant under a structural hypothesis

Date: 28 November 2026. Bounded symbolic exploration following the coefficient-one proof. No numerical search, seed, literature-query repetition, core edit, or publication. Results below need independent review and a separate novelty check.

## Main outcome

A precise structural regime admits the asymptotic constant of the known extremal examples. Let F be fractional matching number. For a sequence of graphs with F tending to infinity, assume there is a vertex partition H,L such that

    |H| = o(F),                 e(H)+e(L) = o(m).

Thus a sublinear set of hubs accounts for almost all edges across the partition, while comparatively few edges lie inside either side. Then the argument below proves

    R >= [(3/2) 2^(2/3) - o(1)] F^(2/3).               (A)

The published generalized-windmill family attains this constant. Consequently it is sharp within this structural regime. For adjacency rank r, the corresponding assumptions |H|=o(r) and e(H)+e(L)=o(m) give

    R >= [3/2 - o(1)] r^(2/3),                         (B)

attained by the manuscript's both-parts-matched family, whose construction operation is prior art. This closes the asymptotic constant inside the stated regime. It does not show that all globally extremal graphs have that regime.

## 1. General parameter lemma

Suppose a feasible fractional matching has mass f>0 and weighted reciprocal mass

    T = sum_e z_e sqrt(d_u d_v) <= alpha m,

where 0<alpha<=1, and suppose the spectral radius satisfies

    rho^2 <= beta m,

where beta>0. The total reciprocal mass S satisfies S<=m rho<=m sqrt(beta m). Complementary weighted Cauchy gives

    R >= f^2/T + (m-f)^2/(S-T)
      >= f^2/(alpha m) + (m-f)^2/[m sqrt(beta m)]
      >= f^2/(alpha m) + sqrt(m/beta)
                         - 2f/[sqrt(beta) sqrt(m)].

The expression consisting of the first two terms has minimum

    C(alpha,beta) f^(2/3),
    C(alpha,beta) = 3/[2^(2/3) (alpha beta)^(1/3)],

over m>0. This follows by differentiation or weighted AM-GM; the minimizing scale is m=(2 sqrt(beta)/alpha)^(2/3) f^(4/3). Also f^2<=R T<=alpha Rm, so f/sqrt(m)<=sqrt(alpha R). Hence

    R + 2 sqrt(alpha/beta) sqrt(R)
        >= C(alpha,beta) f^(2/3).                     (1)

An equivalent explicit lower bound is

    R >= [sqrt(alpha/beta + C(alpha,beta) f^(2/3))
                              - sqrt(alpha/beta)]^2. (2)

Zero complementary mass is handled directly or by continuity; the looser second denominator used here is positive whenever m>0. This lemma needs no integrality or half-integrality of z.

## 2. Finite partition theorem

For an arbitrary partition H,L, write

    h=|H|, l=e(L), c=e(H,L), q=e(H)+e(L), m=c+q.

Start with any feasible fractional matching of mass F>h. Set its edge weight to zero on every edge meeting H. The retained mass f obeys

    f >= F-h,

because the total removed mass is at most the sum of the fractional loads at vertices of H, which is at most h. Its support lies inside L. By AM-GM and the incident constraints,

    T <= (1/2) sum_{v in L} d(v)
       = l+c/2 = alpha m,
    alpha=(l+c/2)/m.

This alpha is positive when f>0 and is at most one.

Split the adjacency matrix A=B+D, with B containing cross edges and D containing edges internal to H or L. The cross graph is bipartite, so ||B||_2<=sqrt(c): in block form its norm is the largest singular value of its biadjacency block, bounded by that block's Frobenius norm. The internal graph has ||D||_2<=sqrt(2q). Therefore

    rho <= sqrt(c)+sqrt(2q),
    beta=min{2, [sqrt(c)+sqrt(2q)]^2/m}

is a valid positive choice in rho^2<=beta m for a nonempty graph.

Substituting these alpha,beta into (1) gives the finite theorem

    R+2 sqrt(alpha/beta) sqrt(R)
        >= C(alpha,beta) (F-h)^(2/3),                 (3)

and the same replacement in (2) gives an explicit finite lower bound. This is an inequality about the original graph and its original degrees. No graph deletion or monotonicity of the Randić index is assumed.

## 3. Sharp structural asymptotics

Under h=o(F), q=o(m), one has

    alpha = 1/2+o(1), beta = 1+o(1), f=(1-o(1))F.

Equation (2) immediately proves (A), because the square-root correction has order F^(1/3), rather than F^(2/3), with bounded alpha,beta. The leading constant is

    C(1/2,1)=3/2^(1/3)=(3/2)2^(2/3).

For rank r, use the classical fractional matching bridge to take a feasible mass F=r/2, without assuming that this is maximum. The identical argument with h=o(r) yields (B).

Sharpness: in G(a,b), with even a,b, put H equal to the b-side and L equal to the a-side. For b~a^(1/3),

    h=b=o(a), q=(a+b)/2=o(ab), m=ab+(a+b)/2,
    r=a+b~a, nu*=nu=(a+b)/2,
    R~(3/2)a^(2/3).

Thus equality of leading constants in (A) and (B) follows. The generalized windmill with a matching only on the large side has the same leading behavior and also lies in the regime; that construction and its matching asymptotics are published in Akbari et al. (2024), Proposition 7. This report claims only the displayed structural lower-bound deduction pending review, not a novel construction or established publication priority.

## 4. Clique-number refinements without a hub hypothesis

The same parameter lemma also improves the unrestricted 3/2 matching coefficient for bounded clique number omega. The classical spectral inequality

    rho^2 <= 2m(1-1/omega)

follows from Cauchy and Motzkin-Straus. For completeness, for a unit Perron vector x, put p_v=x_v^2. Then

    rho^2 = [2 sum_{uv in E} x_u x_v]^2
           <=4m sum_{uv in E} p_u p_v
           <=2m(1-1/omega).

Taking alpha=1, beta=2(1-1/omega) in (1) gives

    R + sqrt[2omega/(omega-1)] sqrt(R)
       >= (3/2)[omega/(omega-1)]^(1/3) F^(2/3).       (4)

This is a derived consequence of a classical spectral premise; no method-priority claim is made. In particular, omega<=3 gives asymptotic matching coefficient

    (3/2)(3/2)^(1/3), approximately 1.71707,

instead of 1.5. In rank language that coefficient is 3^(4/3)/4, approximately 1.08169. For omega=2, (4) recovers the previously derived triangle-free refinement. The single-sided matched windmill obstruction has clique number three, so the omega=3 refinement addresses a relevant extremal class, while still leaving a constant gap.

An alternative self-contained spectral parameter is

    rho^2 <= max_v sum_{u adjacent v} d(u)
           = max_v [m+e(N(v))-e(V\N(v))].

The equality in the second line counts edges according to the partition N(v),V\N(v). In particular, if max_v e(N(v))=o(m), then rho^2<=(1+o(1))m. Together with alpha=1 this improves the leading matching coefficient to 3/2^(2/3), approximately 1.88988. It still misses the family constant because it does not also improve T<=m to T<=(1/2+o(1))m.

## 5. Why the unrestricted improvement is not automatic

The old two losses have separate structural meanings:

1. T<=m assigns all degree volume to the matching support, although extremal hub constructions have T~m/2.
2. rho^2<=2m permits clique-like spectral concentration, although the hub constructions have rho^2~m.

Repairing both yields the sharp structural constant. Neither repair is valid for all graphs, even if F/sqrt(m) tends to infinity.

A concrete connected counterexample to such an inference is a clique K_{2t^2}, with t^3 disjoint paths of length two attached at one common clique vertex (each path contributes two new vertices). It has a perfect matching, hence F=t^3+t^2. Its edge count is

    m=binom(2t^2,2)+2t^3~2t^4.

The clique spectral radius is 2t^2-1, while the added path edges perturb the spectral norm by at most their Frobenius norm 2t^(3/2)=o(t^2). Hence rho^2/m tends to two. Taking matching weights one on the peripheral pair edges and on a perfect matching of the clique gives

    T~2t^4~m,

because all but one of the clique matching edges have both endpoint degrees 2t^2-1; the exceptional edge contributes only order t^(5/2). Also F/sqrt(m) tends to infinity. Thus both old upper bounds can remain nearly tight in that parameter range. The actual Randić index is order F, dominated by the t^3 peripheral edges of weight 1/sqrt(2), so this graph is far from extremal for R/F^(2/3). A proof for all graphs must exploit small R as an additional condition, rather than assuming the desired degree structure from a large matching alone.

The full-rank assertion can also be checked symbolically: each added two-vertex path block is [[0,1],[1,0]], whose inverse has zero diagonal. Its Schur-complement contribution at the attachment vertex is zero, leaving the nonsingular even-order clique block. No numerical certificate is required for this counterexample to the proposed parameter inference.

## 6. Remaining gap and disposition

The sharp structural result identifies a concrete next theorem: prove that any sequence approaching the global extremal infimum can be reduced, at negligible cost in R and fractional matching mass, to the small-hub, cross-edge regime. No such reduction is established here. Deleting vertices from the graph is dangerous because R need not decrease; the proved finite partition argument deletes fractional weights only.

The bounded clique refinement and the finite partition theorem are precise completed deductions. They are preferable to further parameter tuning inside a family already proved leading-order optimal. They should receive independent review and a targeted literature audit before being integrated into the manuscript.
