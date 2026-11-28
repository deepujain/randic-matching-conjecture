# Independent review: Randić deletion obstruction and local payment condition

Date: 28 November 2026 UTC. Independent AI mathematical audit. No numerical process, enumeration, random test, literature search, core edit, publication, or further delegation was performed.

Reviewed exact sources:

- `research/overnight-randic-three-scale.md`, SHA-256 `330a09ac77eb49b2c6d380f7a2db20005b03fc425b782a53919cea154d44a313`.
- Definitions of the scale-selected sets and Gamma budget: `research/overnight-extremal-reduction.md`, SHA-256 `883ad49344e1974f70359d0f4aa37d29d21668660669903d1597442405cab1f9`.

## Verdict

**PASS for the exact local payment criterion, its conditional global application, the integral deletion counterexample, its Gamma-budget failure, its exclusion from the particular scale-defined deletion, and the independent-cut counterexample.** The threshold-stalling discussion is also correct as a limitation of those estimates.

**Precise limitation:** the counterexample refutes a generic additive O(number of hubs) deletion bound and a generic discarded-edge Gamma payment claim. It does **not** refute the unproved Gamma-budget inequality for the explicit good-set selection in the reduction report. That selection retains all the padding vertices in this example. The universal sharp target R>=(3/2^(1/3)-o(1))F^(2/3) remains unproved here.

## 1. Local payment criterion

Suppose a hub has c>0 retained neighbors and q discarded neighbors, no hub neighbors, and original degree d=c+q. With original peripheral degree means mu_U and mu_W as defined in the source, changing only the hub denominator gives

\[
\Gamma_v=c\mu_U(1/\sqrt c-1/\sqrt d)
=\frac{q\mu_U\sqrt c}{\sqrt d(\sqrt d+\sqrt c)}.
\]

Its discarded cross-edge contribution is q mu_W/sqrt(d). For q>0, division by the positive factor q/sqrt(d) proves the exact equivalence

\[
\Gamma_v\le R_{vW}
\quad\Longleftrightarrow\quad
\mu_W\ge\mu_U\frac{\sqrt c}{\sqrt d+\sqrt c}.
\]

Because d>=c, the last factor is at most one-half. Hence mu_W>=mu_U/2 suffices. The proposed pointwise degree condition also suffices: if M_W=max d_w and m_U=min d_u satisfy M_W<=4m_U, then every discarded reciprocal square-root degree is at least 1/(2sqrt(m_U)), while mu_U<=1/sqrt(m_U). For q=0, inflation is zero and no mean on the empty set is needed.

These statements concern fixed original peripheral degrees and the specified hub-denominator change. They do not assume peripheral degrees are preserved by arbitrary graph deletion.

## 2. Conditional application with internal hub edges

The extension to the reduction report is valid. Let h=|H|, B=F^(5/6), and eta=h/B=O(F^(-1/3)) tending to zero. Write s=d_H(v), D=d_v, D_0=c+q=D-s. Since s<=h and D>B,

\[
D_0\ge D(1-\eta),\qquad
\sqrt{D/D_0}=1+O(\eta)
\]

uniformly. Removing H-internal edges changes original cross contributions by O(eta R)=o(R), while peripheral original degrees stay fixed.

For clarity, the actual induced hub degree is D'=c+s>=c. Its Gamma term is therefore at most

\[
c\mu_U(1/\sqrt c-1/\sqrt D)
=c\mu_U(1/\sqrt c-1/\sqrt{D_0})
 +c\mu_U(1/\sqrt{D_0}-1/\sqrt D).
\]

Under the source's local mean condition, the first term is at most q mu_W/sqrt(D_0), and the second is O(eta) times the original retained cross contribution. Replacing sqrt(D_0) by sqrt(D) in the paid budget costs another O(eta) factor. Summing yields

\[
\Gamma\le R_{HW}+O(\eta R)\le R_{\rm rest}+o(R).
\]

Hubs with no retained neighbors contribute no Gamma term. Cases q=0 require no payment condition and are harmless. Thus the conditional global comparison has the stated error and direction. The condition need only hold in a suitable aggregate form to close the reduction; it is sufficient per hub, not necessary for every possible global payment argument. The source correctly does not establish it for its selected U.

## 3. Integral construction and exact degrees

Let t be a positive multiple of six, t=6s. Then t³/9=24s³ is an even integer. Thus all nine peripheral groups have integral even size and their internal perfect matchings exist. The nine hub blocks each have t vertices, giving h=9t. The total retained peripheral count is t³ and the discarded padding count is t³/9.

The degree table follows directly from adjacency:

| Vertex class | Original degree | Degree after deleting W |
| --- | --- | --- |
| U | t+1 | t+1 |
| W | 9t | deleted |
| H | 2t³/9 | t³/9 |

The H-U and H-W edge counts are each t⁴, and the U-U matching has t³/2 edges. There are no other edges. The graph is simple and connected: W is nonempty and its vertices are adjacent to all hubs, linking every block, while every U vertex has hub neighbors.

The retained U matching has mass t³/2. A fractional vertex cover with weights one-half on U, one on H, zero on W has total t³/2+9t and covers every original edge. Weak duality can be checked without invoking an LP theorem: for any fractional matching z, sum_e z_e<=sum_e z_e(y_u+y_v)<=sum_v y_v. The same cover after omitting W remains feasible in G'. Therefore both F and F' lie between t³/2 and t³/2+9t, so F'=F+O(t), F'/F tends to one, and the retained matching carries a proportion tending to one of the original maximum fractional mass. No parity assumption about an additional perfect matching is needed.

## 4. Exact Randić formulas and deletion gap

Counting edge types with the degrees above gives exactly

\[
R(G)=\frac{t^4}{\sqrt{(t+1)2t^3/9}}
     +\frac{t^4}{\sqrt{(9t)2t^3/9}}
     +\frac{t^3}{2(t+1)},
\]

\[
R(G')=\frac{t^4}{\sqrt{(t+1)t^3/9}}
      +\frac{t^3}{2(t+1)}.
\]

Their leading coefficients are respectively 2sqrt(2)+1/2 and 3+1/2, giving

\[
R(G')-R(G)=(3-2\sqrt2+o(1))t^2.
\]

The coefficient is positive because 9>8. Since h=9t and F~t³/2, this gap is neither O(h) nor o(F^(2/3)). All U degrees are preserved exactly, R(G)=O(F^(2/3)), and h=o(F). The internal edges number t³/2, while m=2t⁴+t³/2 and m'=t⁴+t³/2; hence the internal-edge proportion tends to zero in both graphs. These additional hypotheses therefore do not rescue a generic deletion comparison.

Here R_rest is exactly the original H-W contribution. No periphery-degree inflation or hub-internal edge is present, so Gamma is precisely the change of the retained H-U contribution. Consequently

\[
\Gamma-R_{\rm rest}=R(G')-R(G)
=(3-2\sqrt2+o(1))t^2>0
\]

eventually. This genuinely violates the generic Gamma<=R_rest+o(F^(2/3)) claim for this chosen deletion.

The local diagnosis is also correct: mu_W/mu_U=sqrt(t+1)/(3sqrt(t)) tends to one-third, whereas c=q gives the exact required factor 1/(sqrt(2)+1), greater than one-third. Thus the sufficient local payment condition fails on every hub eventually.

## 5. Why the explicit scale-defined reduction survives this example

With the original graph's F~t³/2, its selection thresholds have orders

\[
a=\Theta(t^{3/4}),\quad A=\Theta(t^{9/8}),\quad
B=\Theta(t^{5/2}),\quad\delta=\Theta(t^{-1/16}).
\]

Both t+1 and 9t lie between a and A eventually. The hub degree 2t³/9 exceeds B, and no peripheral vertex exceeds B. Thus the scale-defined hub set is exactly the constructed H for sufficiently large t.

Every constructed W vertex has all neighbors in H, so every such vertex belongs to the scale-defined good set. In fact the constructed U vertices pass too: their only neighbor outside H is the matching partner, so d_(V minus H)=1<=delta(t+1) eventually, since delta(t+1)=Theta(t^(15/16)) tends to infinity. The scale-selected retained peripheral set is therefore U union W, and its induced retained graph is the original graph itself for all sufficiently large t.

Hence the generic deletion of the constructed W is not the scale-defined reduction. The counterexample must retain this explicit exclusion whenever promoted publicly; it is not a counterexample to that reduction's still-open budget inequality.

## 6. Independent-part cut counterexample

In I_b joined to K_b, the independent vertices have degree b and the clique vertices degree 2b-1. Therefore

\[
R=\frac{b^2}{\sqrt{b(2b-1)}}+
\frac{b(b-1)}{2(2b-1)},\qquad
R/b\longrightarrow1/\sqrt2+1/4<1.
\]

The strict comparison follows from 1/sqrt(2)<3/4, equivalently 16<18. Thus eventually R<b=sqrt(e(I_b,K_b)), disproving the proposed independent-part cut bound. Since MaxCut>=b², it also disproves R>=sqrt(MaxCut). It does not contradict a small-hub result, because its two classes each have order b.

## 7. Three-scale estimate limitation

For fixed sufficiently small epsilon, for example 0<epsilon<1/6, D=F^(1/3+epsilon)<E=F^(1-3epsilon). The displayed estimates check:

\[
2m/D=O(F^{1-\epsilon})=o(F),\quad
RD=O(F^{1+\epsilon})=o(m),\quad
R\sqrt{DE}=O(F^{4/3-\epsilon})=o(m).
\]

Every counted low-to-middle edge indeed has endpoint product square root at most sqrt(DE). The available cardinality bound O(F^(1-epsilon)) is larger in scale than the minimum hub degree F^(1-3epsilon), so those estimates do not supply small relative hub-degree loss. Raising E to F^(1-epsilon) makes DE=F^(4/3), losing the strict o(m) edge bound. This identifies a failure of that elementary argument; it is correctly not presented as an impossibility theorem for all thresholds or charging methods.

## Disposition

The negative result is mathematically valid at the exact source hash above and may be stated with its precise scope: even exact retained-periphery degree preservation and almost all matching mass do not guarantee an additive O(hub count) deletion cost. The local criterion is a valid conditional route, not an established solution for the scale-selected sets. No unrestricted sharp Randić constant, novelty certification, external human refereeing, or formal verification follows from this review.
