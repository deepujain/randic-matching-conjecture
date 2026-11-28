# Adaptive trimming after the fixed-selection obstruction

Date: 28 November 2026 UTC. Bounded symbolic exploration only. No numerical search, enumeration, core edit, publication, spawning, or literature-priority claim. Only this report was written. The new lemma below requires independent mathematical review before integration.

Inputs read:

- `research/overnight-selected-budget.md`, SHA-256 `8ddbb02a82bb7609f0c4f223b632216c4b4b1db953d391b23959f340d06be232`.
- `research/overnight-randic-three-scale.md`, SHA-256 `330a09ac77eb49b2c6d380f7a2db20005b03fc425b782a53919cea154d44a313`.
- `research/overnight-extremal-reduction.md`, SHA-256 `883ad49344e1974f70359d0f4aa37d29d21668660669903d1597442405cab1f9`.

## Outcome and limit

There is an adaptive, finite peeling rule that preserves almost all fractional matching mass and the induced structural regime, while preventing arbitrarily collapsed retained hub degrees. It removes the actual fixed-selection counterexample, including its connected version, without relying on connected components or small fractional vertex loads.

The proved original-index control still loses a factor g(F) tending to infinity, which may be chosen arbitrarily slowly. For example it can give R_new<=(1+o(1))loglog(F) R with F_new~F. **It does not give R_new<=R+o(F^(2/3)), and does not close the sharp unrestricted constant.** This is a completed adaptive-cleanup lemma and an explicit quantitative limitation, not a solution of the remaining comparison problem.

## 1. A general degree-volume peeling lemma

Let H and U be disjoint vertex sets in a finite simple graph. Original degrees are denoted d_v throughout. Suppose every u in U has

\[
d_H(u)\ge(1-\delta)d_u,
\]

and every u in U has d_u<=A_0, where A_0>0. Let z be any feasible fractional matching supported on E(U), of mass f. Let R and m be the ordinary Randić index and edge count of the original graph. Choose constants

\[
0<\delta<\theta<1,\qquad0<\varepsilon<1.
\]

Start with current sets H_0=H and U_0=U. Repeatedly perform either available operation:

1. Remove a hub v if its number of neighbors in the current peripheral set is at most epsilon d_v.
2. Remove a peripheral vertex u if its number of neighbors in the current hub set is less than (1-theta)d_u.

All comparisons use original degrees in their right sides. Stop when no operation applies. Each operation removes one vertex, so the procedure terminates. The order of operations may be arbitrary. Write H_* and U_* for the terminal sets, and V_del for the set of removed peripheral vertices.

Then

\[
\boxed{\sum_{u\in V_{\rm del}}d_u\le
\frac{2\varepsilon m}{\theta-\delta}.}                 \tag{1}
\]

Moreover, restricting z to E(U_*) loses mass at most

\[
\boxed{p\le
\left(\frac{2\varepsilon mR^2A_0}{\theta-\delta}\right)^{1/3}.} \tag{2}
\]

The terminal sets satisfy

\[
d_{H_*}(u)\ge(1-\theta)d_u\quad(u\in U_*),\qquad
 d_{U_*}(v)>\varepsilon d_v\quad(v\in H_*).            \tag{3}
\]

These statements remain valid if either terminal set is empty. In an asymptotic application where the retained mass lower bound is positive, neither can be empty.

### Proof of the degree-volume bound

Initially every u has at least (1-delta)d_u hub neighbors. At the moment u is removed it has fewer than (1-theta)d_u remaining hub neighbors. Consequently it has already lost more than (theta-delta)d_u incident edges through earlier hub removals.

Charge those lost edges when their hub was removed, while u was still present. A removed hub v had at most epsilon d_v current peripheral neighbors. Summing its charges over all removed hubs is therefore at most epsilon sum_(v in H)d_v<=2epsilon m. Every edge has only one hub endpoint, and no removed peripheral vertex is charged for edges lost after it leaves. Summing over removed peripheral vertices proves (1). The possible cascading loss of hub neighbors does not multiply the charge budget.

### Proof of the matching-loss bound

Let E_del contain the z-support edges with at least one endpoint in V_del, and p=sum_(e in E_del)z_e. If p=0 there is nothing to prove. Otherwise orient each edge of E_del toward one selected deleted endpoint u_e; call the other endpoint v_e. Fractional loads imply

\[
\sum_{E_{\rm del}}z_e d_{u_e}\le\sum_{V_{\rm del}}d_u=:V,
\qquad
\sum_{E_{\rm del}}z_e d_{v_e}\le A_0p.
\]

Cauchy gives T_del=sum z_e sqrt(d_(u_e)d_(v_e))<=sqrt(VA_0p). Weighted Cauchy and 0<=z_e<=1 then give

\[
p^2\le\left(\sum_{E_{\rm del}}\frac{z_e}{\sqrt{d_{u_e}d_{v_e}}}\right)T_{\rm del}
\le R\sqrt{VA_0p}.
\]

Squaring and dividing by p>0 yields p³<=R²VA_0. Substituting (1) proves (2). This bound handles edges with only one deleted endpoint; it does not incorrectly assume both endpoints lie in V_del.

The stopping conditions prove (3). This completes the lemma.

## 2. Apply it to the accepted mass-localization sets

Assume F tends to infinity, C>0 is fixed, and R<=C F^(2/3). Use the original reduction's H and U, delta=F^(-1/48), and its feasible matching mass

\[
f\ge F-K_CF^{47/48},\qquad K_C=4C^2+3C.
\]

The accepted scale estimates give

\[
m\le2C^2F^{4/3},\quad |H|\le4C^2F^{1/2},\quad
 e(H)\le8C^4F,\quad e(U)\le\delta m.                 \tag{4}
\]

Let g=g(F) be any function with

\[
g\longrightarrow\infty,\qquad g\le F^{1/24}
\]

for sufficiently large F. Logarithms or iterated logarithms are examples; the cap is only a convenient sufficient restriction.

First discard peripheral vertices with degree above

\[
A_0=F^{1/3}g^{1/4}.
\]

Call the remaining peripheral set U_0. Zero the corresponding matching weights. The loss is at most 2m/A_0<=4C²F g^(-1/4). All remaining vertices still have their original H neighbors, so d_H(u)>=(1-delta)d_u remains valid. Also A_0<=F^(11/32)<F^(3/8) by the chosen cap, so this step only trims the already selected U.

Now run the general peeling lemma on H,U_0 with

\[
\theta=g^{-1/4},\qquad\varepsilon=g^{-2}.
\]

For sufficiently large F, delta<=theta/2: indeed delta/theta<=F^(-1/96). From (1), the deleted peripheral original-degree volume is at most

\[
V\le4\varepsilon m/\theta
\le8C^2F^{4/3}g^{-7/4}.
\]

Using A_0 and R²<=C²F^(4/3) in p³<=R²VA_0 gives

\[
p^3\le8C^4F^3g^{-3/2},\qquad
p\le2C^{4/3}Fg^{-1/2}.
\]

Thus the final retained feasible matching mass f_* satisfies the explicit estimate

\[
\boxed{f_*\ge F-K_CF^{47/48}
-4C^2Fg^{-1/4}-2C^{4/3}Fg^{-1/2}=(1-o(1))F.}        \tag{5}
\]

No extra numerical search, matching optimization, or half-integrality is required. The algorithm is defined from original degrees, current adjacency counts, and the previously available feasible matching.

## 3. The induced structural regime survives adaptive peeling

Let G_*=G[H_* union U_*] with recomputed degrees d^*_v, fractional matching number F_*, edge count m_* and Randić index R_*. By extension by zero and the retained matching,

\[
f_*\le F_*\le F,
\]

so F_*/F tends to one. From the stopping conditions,

\[
d^*_u\ge(1-\theta)d_u\quad(u\in U_*),\qquad
 d^*_v>g^{-2}d_v\quad(v\in H_*).                     \tag{6}
\]

For the retained matching let T_* use original degrees. Then f_*²<=RT_* and T_*<=sum_(U_*)d_u/2. The retained cross-edge count is therefore at least

\[
e(H_*,U_*)\ge(1-\theta)\sum_{U_*}d_u
\ge2(1-\theta)f_*^2/R.
\]

Since m<=2R²,

\[
\frac{m_*}{m}\ge(1-\theta)\frac{f_*^2}{R^3}
\ge\frac{1-\theta}{C^3}(f_*/F)^2.
\]

This is bounded away from zero eventually; m_*<=m. Thus m_*=Theta(m). Equation (4) still bounds internal edges of the smaller sets, so

\[
|H_*|=o(F_*),\qquad e(H_*)+e(U_*)=o(m_*).
\]

The accepted sharp structural theorem therefore applies to G_*. This conclusion does not yet transfer its sharp bound back to R with coefficient one.

## 4. Proved original-index control and its precise loss

Every retained cross-edge weight inflates by at most

\[
\frac{g}{\sqrt{1-\theta}}
\]

relative to its original weight, by (6). Every retained U_*-internal weight inflates by at most 1/(1-theta). For sufficiently large g the first factor is the larger. As before, H_*-internal edges have recomputed total Randić contribution at most |H_*|/2. Consequently

\[
\boxed{R_*\le\frac{g}{\sqrt{1-g^{-1/4}}}R
+2C^2F^{1/2}=(1+o(1))gR.}                           \tag{7}
\]

The additive term is negligible relative to R: F²<=Rm and m<=2C²F^(4/3) imply R>=F^(2/3)/(2C²). Alternatively the already proved constant-one theorem gives a stronger scale lower bound.

The hub-denominator part alone also has the explicit bound

\[
\Gamma_*\le(g-1)R_{X,*},
\]

where R_(X,*) is the original-degree contribution of the finally retained cross edges. This follows from sqrt(d_v/d^*_v)<g at every retained hub. It caps inflation but does not pay it from discarded edges.

A chosen g=loglog(F), for sufficiently large F, makes the multiplicative loss grow very slowly. More generally one may prescribe any arbitrarily slowly diverging g subject to the harmless cap. This is still not 1+o(1). It does not improve the known universal lower coefficient by applying the structural theorem and dividing by g.

## 5. The connected fixed-selection counterexample is removed

Use the exact family in `overnight-selected-budget.md`. Its global F~t^300/2 and initial good set contains the core large part plus U_g, while W_g is excluded. For any admissible g tending to infinity,

\[
A_0\sim2^{-1/3}t^{100}g^{1/4}.
\]

Thus the additional upper-degree trim eventually keeps both the core large-part vertices (degree t^100+1) and U_g vertices (degree t^75+1).

Every gadget hub has current peripheral-neighbor count t^183 and original degree L~t^252. Their ratio is asymptotic to t^(-69). The permitted cap g<=F^(1/24) gives epsilon=g^(-2)>=F^(-1/12), of order at least a constant times t^(-25). Hence t^(-69)<epsilon eventually, and all gadget hubs are peeled. Once they are gone, every U_g vertex has zero remaining hub neighbors and is peeled too.

Core hubs retain their entire core peripheral neighborhoods and have degree ratio tending to one, so they are not peeled. Core peripheral vertices have hub fraction 1-1/(t^100+1)>1-theta eventually. They stay. The final graph is exactly the core.

This remains true after the connecting hub-to-hub bridge is added. It changes no peripheral-neighbor count. Removing the gadget hub only deletes that bridge at the core hub, whose peripheral-neighbor ratio still tends to one. Thus the cleanup addresses the connected obstruction, not just a disjoint-component shortcut. It also removes U_g despite its vertices all having load one in an optimal original matching: the criterion uses adaptive neighborhood survival rather than matching load.

The discarded gadget matching mass is o(F), and the resulting R_* is the core's index. This verifies the intended repair on the known adversarial family. It is not evidence that all possible high-inflation configurations have now been removed at coefficient-one cost.

## 6. Why this proof still cannot give the desired additive budget

The useful general estimate is

\[
p/F\le\left(\frac{2\varepsilon mR^2A_0}
{(\theta-\delta)F^3}\right)^{1/3}.
\]

At the bounded-ratio scales with A_0=F^(1/3)L, it yields a loss controlled by a constant times [epsilon L/(theta-delta)]^(1/3). The preliminary degree trim requires L tending to infinity to make its cardinality loss o(F), while original-degree preservation asks theta tending to zero. To make the displayed mass bound o(F), this proof must force epsilon small. Its worst-case hub inflation estimate epsilon^(-1/2) therefore grows rather than tending to one.

This is a precise limitation of the present charging bound, not an impossibility theorem for adaptive trimming itself. The local reciprocal-degree payment criterion could improve the situation on hubs whose discarded neighbors actually pay for their inflation; that information is not captured by (1)--(2). A successful sharp-constant proof still needs a global payment estimate, an adaptive rule exploiting such payment, or a direct original-degree argument.

## Disposition

Completed new partial result: adaptive peeling with a proved total deleted-degree budget, oriented weighted-Cauchy control of the lost matching mass, preservation of the structural regime, and an arbitrarily slowly diverging original-index loss factor. It explicitly defeats the accepted connected fixed-selection gadget. Independent review remains required.

Not completed: R_*<=R+o(F^(2/3)), the sharp unrestricted Randić coefficient, or a novelty assessment. The ability to choose g very slowly diverging must not be rewritten as a coefficient-one comparison.
