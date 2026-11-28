# Independent review: extremal mass localization and the inflation defect

Date: 28 November 2026 UTC. Role: independent AI mathematical reviewer. No numerical search, enumeration, experiments, literature search, core edits, publication, or delegation was performed.

Exact reviewed source:

- `research/overnight-extremal-reduction.md`, SHA-256 `883ad49344e1974f70359d0f4aa37d29d21668660669903d1597442405cab1f9`.
- Conditional structural theorem used as input: `research/overnight-asymptotic-next.md`, SHA-256 `d3d24c6a02f6dfb5ebbcc6566f6ab087d8899cfe5f39f8a8c94c34252a8017ee`, already independently accepted, including the verified one-word terminology correction.

## Verdict and exact scope

**PASS for the scale estimates, fractional-mass localization, induced structural reduction, matching and edge retention, degree retention on U, exact comparison involving Gamma, and clique-padding obstruction. No blocking mathematical error found.**

**NOT PROVED:** the source's inequality (15), Gamma<=R_rest+o(F^(2/3)), or any equivalent original-index control. This is a sufficient additional assertion for the particular reduction, not a necessary condition for every possible solution of the unrestricted problem. The source correctly labels it missing. None of the accepted lemmas proves an unrestricted sharp asymptotic Randić coefficient.

All asymptotic assertions below hold for fixed C>0 along graph sequences with F tending to infinity and R<=C F^(2/3). Constants may depend on C. Original degrees are kept until the source explicitly introduces induced degrees d'.

## 1. Scale and elementary threshold estimates

Weighted Cauchy for an optimal fractional matching z and AM–GM give F²<=Rm. Rayleigh/Cauchy and rho²<=2m give R>=sqrt(m/2). Therefore

\[
C^{-1}F^{4/3}\le m\le2C^2F^{4/3}.
\]

For a threshold D>0, the degree sum gives |{d>D}|<=2m/D. Every edge with both endpoint degrees at most D has original Randić weight at least 1/D, hence e({d<=D})<=RD. With D=F^(1/2), these become |H_D|=O(F^(5/6)) and e(L_D)=O(F^(7/6))=o(m).

The caveat concerning e(H_D) is essential and correctly retained. Neither of these elementary estimates controls high-high edges. The report does not silently infer the old full partition hypothesis from them.

## 2. Localization losses and exponents

For F>1 the thresholds satisfy a=F^(1/4)<A=F^(3/8)<B=F^(5/6), and 0<delta=F^(-1/48)<1. In particular the eventual sets H={d>B} and U subset {a<=d<=A} are disjoint.

| Deleted matching weights | Verified upper loss | Exponent check |
| --- | --- | --- |
| Edges meeting {d>A} | 2m/A<=4C²F^(23/24) | 4/3-3/8=23/24 |
| Remaining edges with an endpoint d<a | R sqrt(aA)<=C F^(47/48) | 2/3+(1/4+3/8)/2=47/48 |
| Edges meeting a bad medium-degree vertex | 2R delta^(-1)sqrt(B/a)<=2C F^(47/48) | 2/3+1/48+(5/6-1/4)/2=47/48 |

The first and third losses use vertex capacities: summing loads over a deleted vertex set counts every affected edge at least once. The second loss is valid because all remaining endpoint degrees are already at most A. For each such edge, z_e<=sqrt(aA) z_e/sqrt(d_ud_v); summing the weighted original Randić contribution is at most R because 0<=z_e<=1.

For the third step, a bad vertex v has a<=d_v<=A and more than delta d_v neighbors outside H. Those neighbors have degree at most B. Its Randić contribution to those neighbors is greater than

\[
\frac{\delta d_v}{\sqrt{d_v B}}\ge\delta\sqrt{a/B}.
\]

Summing over bad vertices counts every original edge at most twice, giving the stated cardinality bound. A surviving medium-degree vertex has at most delta d_v neighbors outside H, exactly the defining condition d_H(v)>=(1-delta)d_v for U. All retained matching edges therefore lie in E(U).

The losses add to

\[
f\ge F-4C^2F^{23/24}-3CF^{47/48}
\ge F-(4C^2+3C)F^{47/48}.
\]

The final simplification uses F>1 and 23/24<47/48. A possibly negative finite right side is harmless; asymptotically f/F tends to one. The construction only zeros fractional weights, with no use of monotonicity of R under deletion.

## 3. Induced graph and retained degrees

Let G'=G[H union U]. The retained matching is feasible in G', while any matching of G' extends by zero to G. Hence f<=F'<=F and F'/F tends to one. This is valid for fractional matchings and does not depend on preservation of graph degrees.

For each u in U, every neighbor in H is retained. Therefore

\[
(1-\delta)d_u\le d'_u\le d_u.
\]

This assertion applies only to U. It does not control the degree ratio d'_v/d_v at a hub v in H, and the report correctly identifies that distinction as the unresolved analytical issue.

The hub count is at most 2m/B<=4C²F^(1/2). Thus e(H)<=|H|²/2<=8C^4F=o(m). With D_U=sum_U d_u and c=e(H,U), the defining neighbor condition gives

\[
c\ge(1-\delta)D_U,\qquad
2e(U)\le\delta D_U\le2\delta m.
\]

The second assertion holds because every U-to-U incidence is an incidence from U to the complement of H; all degrees here are original degrees.

For the retained matching, weighted Cauchy with original degrees gives f²<=R T_U. Its incident constraints give

\[
T_U\le\frac12\sum_{u\in U}d_u=D_U/2.
\]

Consequently m'>=c>=2(1-delta)f²/R. Using m<=2R² gives precisely

\[
\frac{m'}m\ge(1-\delta)\frac{f^2}{R^3}
\ge\frac{1-\delta}{C^3}(f/F)^2.
\]

This is eventually a positive constant, while m'<=m because G' is induced. It follows that m'=Theta(m). Therefore e(H)=o(m') and e(U)<=delta m=o(m'), and |H|=O(F^(1/2))=o(F'). This proves every stated part of the induced structural regime. Hubs that become isolated in G' do not invalidate the argument; they only increase the harmless count |H| and contribute no edge weight.

## 4. Exact Gamma comparison and missing budget

Write R_U and R_X for the original-degree contributions from E(U) and E(H,U), and R_rest=R-R_U-R_X>=0. For every hub v having a U neighbor, d'_v>0, so

\[
r_v=\sum_{u\in U\cap N(v)}(d_ud_v)^{-1/2},\quad
\Gamma=\sum_v r_v(\sqrt{d_v/d'_v}-1)
\]

are well-defined, with Gamma>=0. Isolated retained hubs are excluded from this sum and require no division.

On a cross edge, original-to-induced weight inflation is the product of sqrt(d_u/d'_u) and sqrt(d_v/d'_v). The former is at most (1-delta)^(-1/2) for u in U. Hence the recomputed cross contribution is at most (1-delta)^(-1/2)(R_X+Gamma). Similarly the U-internal contribution is at most (1-delta)^(-1)R_U.

For H-internal edges, d'_v is at least the internal H degree. Replacing total degrees by those internal degrees increases the summands, and the resulting graph has ordinary Randić index at most |H|/2 by edgewise AM–GM. Isolated vertices do not create a summand. Finally (1-delta)^(-1/2)<=(1-delta)^(-1), so

\[
\boxed{R'\le\frac{R-R_{\rm rest}+\Gamma}{1-\delta}+\frac{|H|}2.}
\]

This comparison is proved exactly, with the source's coefficients and direction.

If one additionally proved Gamma<=R_rest+o(F^(2/3)), it would imply R'<=R+o(F^(2/3)): delta R=o(F^(2/3)), 1-delta tends to one, and |H|=O(F^(1/2)). The conditional structural theorem would then transfer its sharp leading coefficient from R' to R because F'/F tends to one.

However, none of the preceding estimates bounds Gamma by that discarded-edge budget. They only preserve U degrees. The comparison is not a proof of its own desired right-side simplification. In particular, the facts m'=Theta(m) and F'~F do not by themselves control this index inflation. The source correctly leaves inequality (15) open and permits a different retained set or argument if it fails. A claim that Gamma=o(R) is not needed, and is not proved here either.

## 5. Clique-padding obstruction, including connected graphs

For even t, the single-sided matched K_(t³,t) has a perfect matching by using t/2 original matched pairs to supply the cross-matched endpoints. Thus F_0=(t³+t)/2. Direct edge counting gives m_0=t⁴+t³/2 and

\[
R_0=\frac{t^3}{2(t+1)}+\frac{t\sqrt{t^3}}{\sqrt{t+1}}
\sim\frac32t^2.
\]

For fixed kappa>0, the added disjoint clique has k=floor(kappa t²) tending to infinity. Its fractional matching number and Randić index are both k/2; the fractional statement also holds for odd k, by uniform edge weights 1/(k-1). Additivity therefore gives

\[
F\sim t^3/2,\quad m\sim(1+\kappa^2/2)t^4,\quad
R/F^{2/3}\longrightarrow3/2^{1/3}+\kappa/2^{1/3}.
\]

For any partition of the full graph, if x clique vertices lie in one part, internal clique edges number

\[
\binom x2+\binom{k-x}2
=(x-k/2)^2+k^2/4-k/2\ge k^2/4-k/2.
\]

The denominator's asymptotic above yields the claimed uniform obstruction

\[
\liminf\frac{e(H)+e(L)}m\ge\frac{\kappa^2}{4+2\kappa^2}>0.
\]

It holds independently of the partition sizes. Choosing any sufficiently small fixed kappa places the limiting R/F^(2/3) ratio below any specified fixed threshold strictly greater than 3/2^(1/3), while retaining a positive internal-edge proportion.

The connected modification is valid. Add one bridge from a base small-side vertex of degree t³ to a clique vertex of degree k-1=Theta(t²). The existing fractional perfect matchings extend by assigning zero to the bridge, so the new F remains half the total order. Edge count changes by one, and internal clique edges remain unchanged for every partition.

For R, the base endpoint's old incident Randić mass is t^(3/2)/sqrt(t+1)=O(t); its relative factor changes by O(t^(-3)). The clique endpoint's old incident mass is exactly one; its relative factor changes by O(t^(-2)). The new bridge weight is O(t^(-5/2)). Thus the absolute Randić change is O(t^(-2)), in particular o(t²), as required. The connected examples preserve both limiting formulas.

This disproves the full-graph partition implication under the stated bounded-ratio hypothesis. It does not disprove a negligible-matching-mass reduction: the added clique has only O(t²)=o(F) mass. Nor does it disprove a structural theorem about sequences approaching the unknown global infimum, since kappa is fixed rather than tending to zero in the obstruction.

## Disposition

The localized induced structural reduction is independently accepted at the exact source hash above. Its substantive open step remains original-index control via a budget such as Gamma<=R_rest+o(F^(2/3)). No unrestricted sharp Randić theorem follows until that additional step, or a different valid reduction, is supplied and checked. Mathematical validity of the completed lemmas does not establish their publication priority or external peer review.
