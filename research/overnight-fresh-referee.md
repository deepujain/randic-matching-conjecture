# Fresh skeptical referee: constant-one fractional-matching bound

Audit timestamp: 2026-11-28T06:49:25Z. This is an independent mathematical
reading of the two files below, not a vote based on existing audit summaries.
No existing PASS report was used. No graph enumeration, randomized search,
numerical optimization, publication, or core-file modification was performed.

## Scope and immutable identification

The reviewed SHA-256 contents were:

| File | SHA-256 |
| --- | --- |
| `CONSTANT-ONE.md` | `925c440b9637e3ca112d73c289699a1d48eb8151790242df04efa8e0c6c3dec1` |
| `manuscript.tex` | `8fdf46aeedd298c1815d574f00e2da2316993d2ce0174f2ef24a3a9d3f68d0fb` |

The task is complete when every inequality in the constant-one argument,
its endpoint conventions, its rank implication, and the square-root
asymptotic refinement have been independently derived or identified as an
explicit classical input. The boundary is read-only apart from this note.
The plan was: inspect definitions; verify classical premises; reconstruct the
weighted inequalities and their constrained optimization; expand the scalar
certificate; handle all boundary cases; derive the rank and asymptotic
consequences; report defects and limits. Each step was completed.

## Verdict

I find no mathematical defect in the proof of

\[
R\ge F^{2/3},\qquad \nu\le R^{3/2},\qquad r\le2R^{3/2},
\]

or in the claimed refinement

\[
R\ge1+\frac32F^{2/3}-\sqrt{1+3F^{2/3}}.
\]

The first proof depends on the credited classical order bound. Given that
input, its new inequality chain is complete for all finite simple undirected
graphs. The uniform constants are attained at a single edge. This verdict
does not certify novelty, priority, publication readiness, a best asymptotic
coefficient, or formal proof-assistant verification.

## Classical premise and disconnected graphs

The needed premise is the ordinary Randić bound
\(R\ge\sqrt{n-1}\) for a graph of order \(n\) without isolates. It is
the stated Bollobás--Erdős result, rather than a result about Randić energy
or a different normalization.

I inspected live indexed text for the cited
[Favaron--Mahéo--Saclé survey](https://match.pmf.kg.ac.rs/electronic_versions/Match47/match47_7-23.pdf).
Its Theorem 4.1(1) explicitly gives the minimum-degree-at-least-one premise
and the required square-root bound. The ordinary-index definition and the
same no-isolates assertion are also independently corroborated by the
introductory statement of
[The weighted version of the handshaking lemma with an application](https://link.springer.com/article/10.1186/1029-242X-2014-351).
Direct PDF extraction through the web tool returned no readable lines; the
PDF screenshot endpoint did not expose pixels to this audit, and shell
download was unavailable because DNS resolution failed. Consequently this
is indexed-source corroboration of the theorem, not a fresh reconstruction
of the original 1998 proof or a visual verification of the printed page.

Independently, the manuscript's component extension is valid even if one
starts with a connected-only version: writing \(a_i=n_i-1\ge1\),

\[
\left(\sum_i\sqrt{a_i}\right)^2
\ge\sum_i a_i+k(k-1)
=n+k^2-2k\ge n-1,
\]

since the final difference is \((k-1)^2\). Each component uses its own
unchanged degrees, so the index is additive. The extra extension is harmless.

For the other classical ingredients, no citation is needed for validity:
\(x_v=\sqrt{d_v}\) gives \(x^TAx=2S\), \(x^Tx=2m\), hence
\(S\le m\rho\). Cauchy gives \(m^2\le RS\). Finally symmetry implies
\(\rho^2\le\sum_i\lambda_i^2=2m\), including disconnected graphs.
Thus \(S\le m\sqrt{2m}\) and \(R\ge\sqrt{m/2}\) follow with the
displayed constants.

## Independent reconstruction of the complementary-weight step

Write \(a_e=\sqrt{d_ud_v}>0\). The feasible region for fractional matchings
is compact and nonempty, so an optimal \(z\) exists. Vertex feasibility
implies \(0\le z_e\le1\), although the manuscript only needs to impose
nonnegativity explicitly. Put \(F=\sum z_e\), \(S=\sum a_e\), and
\(T=\sum z_ea_e\). Then

\[
T\le\frac12\sum_{uv}z_{uv}(d_u+d_v)
=\frac12\sum_vd_v\sum_{e\ni v}z_e\le m.
\]

For a nonempty graph \(F\ge1\), so \(T>0\). Weighted Cauchy gives

\[
F^2\le\left(\sum_ez_e/a_e\right)T,
\qquad
(m-F)^2\le\left(\sum_e(1-z_e)/a_e\right)(S-T).
\]

Adding the resulting bounds is legitimate because the two left index
portions sum exactly to \(R\). If \(m>F\), some \(1-z_e>0\), so
\(S-T>0\). There is no negative complementary weight and no omitted zero
denominator in the regime in which the split bound is used.

If \(m=F\), the \(m\) weights, each at most one, must all be one.
Feasibility then forces maximum degree one. Hence this graph is a disjoint
union of edges and isolates, with \(R=F=m\). The special treatment is
correct and avoids dividing by zero.

## Constraint direction and scalar certificate

For \(m>F\), replace \(S\) by \(C=m\sqrt{2m}\): this increases the
second denominator and therefore decreases the claimed lower bound. The
unconstrained minimum of

\[
g(T)=F^2/T+(m-F)^2/(C-T)
\]

occurs at \(T_*=FC/m=F\sqrt{2m}\). Indeed
\(g'(T)=-F^2/T^2+(m-F)^2/(C-T)^2\), whose sign is nonpositive exactly
when \(T\le T_*\). Thus the replacement \(T\mapsto m\) is valid when
\(m\le2F^2\), since then \(T_*\ge m\). The manuscript uses exactly
this condition. The denominator \(C-m=m(\sqrt{2m}-1)\) is positive.
At \(m=2F^2\), the stationary point sits at the endpoint; monotonicity
and the resulting non-strict bound still hold. For \(m>2F^2\), the
separate spectral argument gives \(R>F\ge F^{2/3}\). There is no gap
between the regimes.

I recomputed the algebra by first reducing

\[
B(F,m)-t^2
=\frac{x^3-2t^2x^2+(2t^2-4t^3)x+4t^6}{2x(x-1)},
\quad F=t^3,\ m=x^2/2.
\]

Substituting \(x=t^2u\) gives precisely the numerator
\(t^6[u^3-2u^2-(4/t-2/t^2)u+4]\), so the manuscript's factor is
\(F^2\), with no missing power or factor of two.

For \(F\ge3\), the exact facts \(3>1000/343\) and
\((4/t-2/t^2)'=4(1-t)/t^3\le0\) imply
\(c<91/50<11/6\). Non-strict \(c\le91/50\), as written, is enough.
The SOS expansion is exact: its quadratic coefficient is
\(-10/3+4/3=-2\), its linear coefficient is
\(25/9-83/18=-11/6\), and its constant is
\((6889+23)/1728=4\). For \(u\ge0\), every square term has
nonnegative coefficient and \(23/1728>0\). Replacing \(c\) by \(11/6\)
therefore weakens the lower bound in the correct direction. The cubic is
strictly positive. This proves the large-mass case without a numerical scan.

## Small masses, isolates, and equality coefficients

Summing the vertex constraints gives \(2F\le n\) after removing isolates.
For \(1\le F\le3\), let \(h(F)=2F-1-F^{4/3}\). Its second derivative
is \(-4F^{-2/3}/9<0\). Concavity places its values above the chord
between \(h(1)=0\) and \(h(3)=5-3^{4/3}>0\). The latter comparison
is exact because cubing positive quantities gives \(125>81\).
Hence \(\sqrt{n-1}\ge\sqrt{2F-1}\ge F^{2/3}\).
The two arguments overlap at \(F=3\), as required. The proof never
assumes \(F\) integral or half-integral.

If the graph is edgeless, \(R=F=\nu=r=0\); all displayed final bounds,
including the refinement, hold. Adding isolates changes no edge degree,
fractional matching constraint on a nonisolated vertex, index, or nonzero
adjacency rank. Disconnected graphs introduce no additional hypothesis.
At \(K_2\), \(R=F=\nu=1\) and \(r=2\). Therefore an inequality
\(R\ge cF^{2/3}\) cannot have uniform \(c>1\), and an inequality
\(r\le C R^{3/2}\) cannot have uniform \(C<2\). These are uniform
coefficient statements, not asymptotic optimality claims.

## Rank implication

For a real symmetric rank-\(r\) matrix, the coefficient of degree
\(n-r\) in its characteristic polynomial is the signed product of its
\(r\) nonzero eigenvalues. This is nonzero. The same coefficient is the
signed sum of all order-\(r\) principal minors, so at least one such
principal minor is nonsingular. This step would fail without the symmetry
assumption; adjacency here has the required symmetry.

A nonzero determinant has at least one nonzero permutation term. The zero
diagonal excludes fixed points. Each two-cycle yields one graph edge with
weight one. Each permutation cycle of length at least three yields distinct
undirected cycle edges with weight one-half. Distinct cycles have disjoint
vertex sets, and each used vertex has total incident weight exactly one.
Giving zero weight to every other edge yields a feasible fractional matching
on the original graph, of mass \(r/2\). Thus \(r\le2F\) follows without
any cancellation assumption about determinant terms. Together with
\(F\le R^{3/2}\), this proves the rank conclusion.

The manuscript's exponent-sharpness family also survives direct checking:
the stated block product is \((ab-1)I\) because matching permutations
square to the identity and preserve the all-ones vectors. Its degree-based
index and its substitution \(a=t^3-1,b=t-1\) expand to the displayed
formula. With odd \(t\ge3\), both part sizes are even, so both internal
perfect matchings exist. Then \(r\asymp t^3\), \(R\asymp t^2\), which
proves the claimed necessity of the exponent. Priority of the construction
was not assessed here.

## Square-root asymptotic refinement

The mixed inequality follows from the first weighted Cauchy estimate:
\(F^2\le R_zT\le Rm\). Independently weakening the split bound gives

\[
R\ge\frac{F^2}{m}+\frac{(m-F)^2}{m\sqrt{2m}}
\ge\frac{F^2}{m}+\sqrt{m/2}-\frac{\sqrt2F}{\sqrt m}.
\]

The term discarded in the second step is
\(F^2/(\sqrt2m^{3/2})\ge0\). Since
\(F/\sqrt m\le\sqrt R\), adding \(\sqrt{2R}\) to the left does
indeed dominate the negative term; the inequality direction is correct.
Writing \(m=2F^{4/3}v\) reduces the two positive terms to
\(F^{2/3}(1/(2v)+\sqrt v)\), whose global minimum over \(v>0\) is
\(3F^{2/3}/2\) at \(v=1\). No constraint on the actual graph edge
count is needed when taking this weaker global minimum.

Put \(a=3F^{2/3}/2\) and \(y=\sqrt R\ge0\). The inequality
\(y^2+\sqrt2y\ge a\) implies
\(y\ge(\sqrt{2+4a}-\sqrt2)/2\). Squaring the nonnegative right side
gives exactly \(R\ge1+a-\sqrt{1+2a}\). Thus this final squaring
introduces no extraneous sign condition.

The manuscript's short treatment of \(m=F\) is correct. An explicit
way to fill it in is that, for \(m=F>0\), \(R=F\) equals
\(F^2/m+(m-F)^2/(m\sqrt{2m})\); the same subsequent weakening and
global minimization therefore apply. The edgeless case is evaluated
directly. The refinement gives
\(\liminf R/F^{2/3}\ge3/2\) along every sequence with \(F\to\infty\),
since its error divided by \(F^{2/3}\) tends to zero. It establishes
neither attainability of \(3/2\) nor an optimal asymptotic multiplier.

## Findings and remaining limits

There are no required mathematical repairs from this audit. The \(m=F\)
explanation above is an optional exposition improvement. The original
classical theorem was corroborated as described, but not reproved. Nothing
here establishes historical novelty or resolves the separate novelty audit.
No numerical-search evidence or existing verification total supports this
verdict; it rests on the displayed derivations and the explicit classical
input. Only this report was written, and no publication was attempted.
