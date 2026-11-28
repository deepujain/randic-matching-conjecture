# Extremal reduction: a proved mass-localization theorem and the remaining defect

Date: 28 November 2026. Symbolic exploration only; no numerical search,
enumeration, core edit, publication, or literature-priority claim.

Input: `research/overnight-asymptotic-next.md`, SHA-256
`d3d24c6a02f6dfb5ebbcc6566f6ab087d8899cfe5f39f8a8c94c34252a8017ee`.
The existing conditional structural theorem is taken as the target to which
a reduction would apply, not as evidence for the missing reduction.

Plan and finish condition: derive consequences of bounded
\(R/F^{2/3}\); try the full-graph hub claim; either derive a new reduction
or give a rigorous obstruction; identify exactly whether the original
Randić index controls that of any reduced graph. All completed deductions
are distinguished below from the remaining conjectural step.

## Outcome

There is a universal combinatorial reduction under
\(R\le C F^{2/3}\): an explicitly defined induced subgraph has
\(F'=(1-o(1))F\), \(m'=\Theta(m)\), and a partition with
\(h=o(F')\), \(q=o(m')\). Almost all retained fractional matching mass
is carried by vertices whose original degrees survive this reduction to
relative error \(o(1)\).

This goes beyond the earlier theorem, which assumed the partition. The
remaining obstacle is analytical: the retained hub degrees can shrink.
A precise sufficient inequality for that loss is isolated below. It is
not proved here, and no monotonicity of \(R\) under deletion is assumed.

The stronger claim that the *original graph itself* must admit the desired
partition is false under a bounded-ratio hypothesis, even at ratios
arbitrarily close to the known family coefficient from above. An explicit
clique-padding obstruction is given at the end.

## 1. Proved universal scale estimates

Fix \(C>0\), and consider graphs with \(F\to\infty\) and
\(R\le C F^{2/3}\). All degrees in this section and the next two sections
are degrees in the original graph.

For an optimal fractional matching \(z\), weighted Cauchy and AM--GM give

\[
F^2\le\left(\sum_ez_e/\sqrt{d_ud_v}\right)
          \left(\sum_ez_e\sqrt{d_ud_v}\right)\le Rm.
\]

The classical spectral estimate \(R\ge\sqrt{m/2}\) gives the opposite
edge-count estimate. Hence

\[
C^{-1}F^{4/3}\le m\le2C^2F^{4/3}.                 \tag{1}
\]

For any degree threshold \(D\), put \(H_D=\{d_v>D\}\),
\(L_D=V\setminus H_D\). Direct counting gives

\[
|H_D|\le2m/D,\qquad e(L_D)\le RD.                \tag{2}
\]

Thus, for example, \(D=F^{1/2}\) proves
\(|H_D|=O(F^{5/6})=o(F)\) and \(e(L_D)=O(F^{7/6})=o(m)\).
This simple argument does not control \(e(H_D)\); treating it as a full
proof of the old structural hypothesis would be incorrect.

## 2. Proved localization of almost all fractional matching mass

The following explicit thresholds leave comfortable power gaps; their
particular exponents are not claimed optimal. For \(F>1\), define

\[
a=F^{1/4},\quad A=F^{3/8},\quad B=F^{5/6},\quad
\delta=F^{-1/48},\quad H=\{v:d_v>B\},
\]

and define the good set

\[
U=\{v:a\le d_v\le A,\quad d_H(v)\ge(1-\delta)d_v\}.
                                                               \tag{3}
\]

**Mass-localization theorem.** There is a feasible fractional matching
supported on \(E(U)\) with mass

\[
f\ge F-4C^2F^{23/24}-3CF^{47/48}
  \ge F-(4C^2+3C)F^{47/48}.                       \tag{4}
\]

**Proof.** Start with an optimal fractional matching and only zero weights.

First remove weights on edges incident to a vertex of degree greater than
\(A\). The removed mass is at most the number of such vertices, since
each has fractional load at most one. By (1), this loss is at most

\[
2m/A\le4C^2F^{23/24}.                             \tag{5}
\]

All remaining edge endpoints have degree at most \(A\). Among these,
remove weights on edges having an endpoint of degree less than \(a\).
On each such edge, \(\sqrt{d_ud_v}\le\sqrt{aA}=F^{5/16}\). Thus its
weight mass is at most \(F^{5/16}\) times its weighted Randić mass. The
total loss in this step is at most

\[
RF^{5/16}\le CF^{47/48}.                          \tag{6}
\]

Now call a vertex bad if \(a\le d_v\le A\) and
\(d_{V\setminus H}(v)>\delta d_v\). Every neighbor outside \(H\)
has original degree at most \(B\), so its incident Randić sum toward
those neighbors exceeds

\[
\frac{\delta d_v}{\sqrt{d_vB}}
\ge\delta\sqrt{a/B}.
\]

Summing over bad vertices counts any edge at most twice. Consequently

\[
|\mathrm{Bad}|\le2R\delta^{-1}\sqrt{B/a}
\le2CF^{47/48}.                                  \tag{7}
\]

Remove weights meeting these bad vertices, losing at most their number.
The surviving endpoints satisfy (3). Adding (5)--(7) proves (4).
No integrality, half-integrality, or vertex deletion is used in this proof.

## 3. Proved induced reduction with controlled matching mass and edge count

Let \(G'=G[H\cup U]\), with original vertex sets defined in (3). Write
\(F',m',R'\) for parameters recomputed in this induced graph, and
\(d'_v\) for its degrees. Then

\[
F'=(1-o(1))F,\quad m'=\Theta(m),\quad
|H|=O(F^{1/2})=o(F'),\quad e(H)+e(U)=o(m').        \tag{8}
\]

Moreover, for every \(u\in U\),

\[
(1-\delta)d_u\le d'_u\le d_u.                    \tag{9}
\]

**Proof.** The matching from (4) is feasible in \(G'\), so
\(f\le F'\le F\). The latter inequality follows by extending any
fractional matching of \(G'\) by zero; it makes no claim about \(R\).
By (1),

\[
|H|\le2m/B\le4C^2F^{1/2},\qquad
e(H)\le8C^4F=o(m).                               \tag{10}
\]

Put \(D_U=\sum_{u\in U}d_u\). The defining neighbor condition implies

\[
c:=e(H,U)\ge(1-\delta)D_U,\qquad
2e(U)\le\delta D_U\le2\delta m.                  \tag{11}
\]

For the retained fractional matching, let
\(T_U=\sum_{uv\in E(U)}z_{uv}\sqrt{d_ud_v}\), using original
degrees. Cauchy and AM--GM give

\[
f^2\le RT_U,\qquad T_U\le D_U/2.
\]

In particular,

\[
m'\ge c\ge2(1-\delta)f^2/R,
\qquad
\frac{m'}m\ge(1-\delta)\frac{f^2}{R^3}
\ge\frac{1-\delta}{C^3}(f/F)^2.                  \tag{12}
\]

This is a positive limiting lower bound; of course \(m'\le m\).
Equations (10)--(12) establish (8), and retaining every edge from \(U\)
to \(H\) proves (9).

Thus almost all fractional matching mass is carried by a genuine induced
graph in the previously conditional structural regime. What is not yet
proved is \(R'\le R+o(F^{2/3})\). Applying the old theorem to \(G'\)
only gives a bound for \(R'\), until that issue is settled.

## 4. An exact sufficient budget for hub-degree inflation

The proof above preserves the degrees on \(U\), but a retained hub may
have had many neighbors in the discarded set
\(W=V\setminus(H\cup U)\). Here is a precise quantitative version of
the remaining issue.

Let \(R_U\) and \(R_X\) be the original-degree contributions from
\(E(U)\) and \(E(H,U)\), respectively. Put

\[
R_{\rm rest}=R-R_U-R_X\ge0.
\]

For each \(v\in H\) having a neighbor in \(U\), set

\[
r_v=\sum_{u\in U\cap N(v)}\frac1{\sqrt{d_ud_v}},\qquad
\Gamma=\sum_vr_v\left(\sqrt{d_v/d'_v}-1\right).  \tag{13}
\]

All denominators in this sum are positive. By (9), the contribution of
cross edges recomputed in \(G'\) is at most
\((1-\delta)^{-1/2}(R_X+\Gamma)\), and that of \(E(U)\) is at most
\((1-\delta)^{-1}R_U\). Finally the contribution of \(E(H)\), using
the total degrees in \(G'\), is at most \(|H|/2\): replacing those
degrees by the internal degrees only increases this contribution, and
the ordinary Randić index of an \(|H|\)-vertex graph is at most
\(|H|/2\). Hence the **proved** comparison is

\[
R'\le\frac{R-R_{\rm rest}+\Gamma}{1-\delta}
      +\frac{|H|}{2}.                            \tag{14}
\]

The remaining sufficient assertion is

\[
\boxed{\Gamma\le R_{\rm rest}+o(F^{2/3}).}       \tag{15}
\]

This would imply \(R'\le R+o(F^{2/3})\), since
\(\delta R=o(F^{2/3})\) and \(|H|=O(F^{1/2})\). Together with (8)
and the old structural theorem, it would prove the unrestricted leading
coefficient \(3/2^{1/3}\) for fractional matching number. Therefore
(15) must be treated as a substantial missing inequality, not an automatic
deletion estimate. It is not established in this report.

The stronger sufficient assertion \(\Gamma=o(R)\) is unnecessary: the
discarded edges may provide a positive Randić budget paying for a positive
inflation cost. Equation (14) retains that budget. A future proof can
also choose a different retained set if (15) fails for the explicit one
above. No assertion that this particular deletion minimizes \(R\) is made.

## 5. Rigorous obstruction to a full-graph partition theorem

Bounded ratio alone cannot imply \(e(H)+e(L)=o(m)\) in the original
graph. The obstruction persists at ratios arbitrarily close to the known
family coefficient from above.

Let \(t\to\infty\) through even integers. Start with \(K_{a,b}\),
\(a=t^3,b=t\), adding a perfect matching inside the large part only.
This is the known single-sided matched-windmill pattern. It has a perfect
matching: match the \(b\) small-part vertices to the endpoints of
\(b/2\) large-part matching edges, and retain all other matching edges.
Consequently

\[
F_0=(t^3+t)/2,\quad m_0=t^4+t^3/2,\quad
R_0=\frac{t^3}{2(t+1)}+\frac{t\sqrt{t^3}}{\sqrt{t+1}}
    \sim\frac32t^2.
\]

For a fixed \(\kappa>0\), add a disjoint clique on
\(k=\lfloor\kappa t^2\rfloor\) vertices. For large \(t\), its
fractional matching number and Randić index both equal \(k/2\), while
its edge count is \(\binom{k}{2}\). The resulting graph satisfies

\[
F\sim t^3/2,\quad
m\sim(1+\kappa^2/2)t^4,\quad
\frac R{F^{2/3}}\longrightarrow
\left(\frac32+\frac\kappa2\right)2^{2/3}
=\frac3{2^{1/3}}+\frac\kappa{2^{1/3}}.            \tag{16}
\]

For every partition of the entire vertex set, putting \(x\) clique
vertices on one side leaves at least

\[
\binom x2+\binom{k-x}2
=(x-k/2)^2+k^2/4-k/2
\ge k^2/4-k/2
\]

internal clique edges. Thus, independently of the size of either part,

\[
\liminf\frac{e(H)+e(L)}m
\ge\frac{\kappa^2}{4+2\kappa^2}>0.               \tag{17}
\]

If connected examples are desired, join one base vertex and one clique
vertex by a single bridge. The edge count changes by one, the fractional
matching number remains half the total order because both original
components already have fractional perfect matchings, and the Randić
change is \(o(t^2)\). For the latter, the base endpoint can be chosen
on the small side, of degree \(t^3\), and the clique endpoint has degree
\(\Theta(t^2)\); their relative degree changes and the new edge weight
both tend to zero. Hence (16)--(17) survive.

This does not obstruct a reduction discarding negligible matching mass:
the clique carries only \(O(t^2)=o(F)\) fractional mass, and deleting
the disjoint clique decreases \(R\) by additivity. Nor does it refute
a theorem specifically about sequences approaching the *unknown global
infimum*. It refutes only the tempting implication from a bounded small
ratio to the full-graph partition, including every fixed threshold larger
than \(3/2^{1/3}\).

## Disposition

Proved: the scale estimates, mass-localization theorem, induced structural
reduction, quantitative edge retention, and comparison (14). Proved
obstruction: the full-graph partition cannot follow from bounded ratio
alone. Open: a sufficient inflation-budget estimate such as (15), or
another reduction giving the same original-index control.

The remaining question is therefore more precise than the earlier general
request for a hub decomposition: the combinatorial decomposition exists
after negligible fractional-mass loss; the unresolved step is to pay for
the hub-degree inflation with the discarded Randić contribution. No
unrestricted sharp asymptotic theorem or novelty claim is asserted.
