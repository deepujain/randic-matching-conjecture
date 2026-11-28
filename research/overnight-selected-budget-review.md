# Independent review: counterexample to the actual fixed-selection Gamma budget

Date: 28 November 2026 UTC. Independent AI mathematical review. No numerical search, enumeration, computation of sample graphs, literature search, core edit, publication, or further delegation was performed.

Exact inspected sources:

- `research/overnight-selected-budget.md`, SHA-256 `8ddbb02a82bb7609f0c4f223b632216c4b4b1db953d391b23959f340d06be232`.
- The reduction whose sets and budget are tested: `research/overnight-extremal-reduction.md`, SHA-256 `883ad49344e1974f70359d0f4aa37d29d21668660669903d1597442405cab1f9`.

## Verdict and precise scope

**PASS.** This construction genuinely refutes the proposed Gamma<=R_rest+o(F^(2/3)) inequality for the **actual fixed-threshold good-set selection** of the inspected reduction, not just for an arbitrarily chosen deletion. All vertex counts, parity requirements, degrees, optimal matching masses, threshold decisions from the true global F, index powers, and connected modification check correctly.

The counterexample has R/F^(2/3) tending to the known family coefficient 3/2^(1/3), but its selected induced graph satisfies R'/R tending to infinity. Retained peripheral degrees remain exactly unchanged. This refutes that original-index transfer, while leaving the accepted mass-localization and induced structural lemmas intact. It does not refute an adaptive reduction, a direct original-degree proof, or the unrestricted sharp-constant conjecture.

## 1. Integral graph construction and exact original degrees

For positive even integer t, all displayed powers of t are integers, and t^300, t^100 and t^183 are even. Therefore the required perfect matchings exist. The gadget block and group counts agree:

\[
t^{72}t^{75}=t^{147},\qquad t^{72}t^{183}=t^{255}.
\]

Every U_g vertex has t^75 hub neighbors and one matching neighbor. Every gadget hub has t^183 neighbors in its assigned U_g group and t^252 neighbors in W_g. Every W_g vertex has all t^147 gadget hubs as neighbors. Thus the source's exact degrees are

\[
d_{U_g}=t^{75}+1,\quad d_{H_g}=L=t^{252}+t^{183},\quad d_{W_g}=t^{147}.
\]

The corresponding edge counts are exactly t^330, t^399 and t^255/2 for H_g-U_g, H_g-W_g and U_g-U_g, respectively. There are no other gadget edges. The graph is finite and simple. The core's degrees and edge count likewise follow directly from the single-sided matched complete-bipartite construction.

## 2. True maximum fractional matching number

The core has a perfect matching: use t^100/2 original large-side pairs to supply t^100 endpoints matched across to the small side, and keep the remaining original pairs. Its fractional matching number is exactly (t^300+t^100)/2 by the order upper bound.

In the gadget, the U_g perfect matching and a matching from every hub into distinct W_g vertices are disjoint. The latter exists because t^252>=t^147. Their combined mass is t^255/2+t^147. The fractional vertex cover y=1/2 on U_g, y=1 on H_g, y=0 on W_g has the same total. It covers matching edges with sum one, hub-U_g edges with sum 3/2, and hub-W_g edges with sum one. Summing vertex capacities against this nonnegative cover proves the matching upper bound directly. Hence

\[
F(J_t)=t^{255}/2+t^{147}
\]

exactly, attained by an ordinary matching. All U_g vertices have load one in this optimum. Additivity over the disjoint core and gadget gives exactly

\[
F=(t^{300}+t^{100}+t^{255})/2+t^{147}
=(1/2+o(1))t^{300}.
\]

The use of the global F, rather than the gadget's smaller fractional mass, is decisive for the threshold calculation below.

## 3. Original index and edge scale

The core formula has terms asymptotic to t^200/2 and t^200, so R(C_t)~(3/2)t^200. In the gadget the exact index is

\[
R(J_t)=\frac{t^{330}}{\sqrt{(t^{75}+1)L}}
+\frac{t^{399}}{\sqrt{t^{147}L}}
+\frac{t^{255}}{2(t^{75}+1)}.
\]

Since L~t^252, the leading powers are as follows:

| Edge class | Edge-count power | Denominator power | Index power |
| --- | --- | --- | --- |
| H_g-U_g | 330 | (75+252)/2=327/2 | 333/2 |
| H_g-W_g | 399 | (147+252)/2=399/2 | 399/2 |
| U_g matching | 255 | 75 | 180, coefficient 1/2 |

Thus R(J_t)~t^(399/2)=o(t^200), R(G_t)~(3/2)t^200, and

\[
R(G_t)/F^{2/3}\longrightarrow (3/2)2^{2/3}=3/2^{1/3}.
\]

For any fixed C strictly larger than that limit, the reduction's R<=C F^(2/3) premise holds eventually. The core has t^400+t^300/2 edges, and all gadget edge powers are smaller than 400. Hence m~t^400=Theta(F^(4/3)). There is no hidden oversized original index or edge count invalidating the bounded-ratio hypothesis.

## 4. Exact good-set decisions using global F

The source's thresholds satisfy

\[
a\sim2^{-1/4}t^{75},\quad A\sim2^{-3/8}t^{225/2},\quad
B\sim2^{-5/6}t^{250},\quad\delta\sim2^{1/48}t^{-25/4}.
\]

I checked every vertex class:

- Core hubs have degree t^300>B eventually.
- Gadget hubs have degree L~t^252>B eventually.
- Core large-side vertices have degree t^100+1 between a and A. Their fraction of neighbors outside H is 1/(t^100+1)=o(delta), so they belong to U.
- Gadget U_g vertices have degree t^75+1 between a and A. The lower threshold shares exponent 75, but its leading constant is 2^(-1/4)<1, so the lower inequality holds eventually. Their nonhub-neighbor fraction is 1/(t^75+1)=o(delta), so they also belong to U.
- W_g degree t^147 exceeds A~constant times t^112.5, but is less than B~constant times t^250. Therefore these vertices belong to neither H nor U, even though their neighbors all lie in H.

No other vertex class exists. The actual H is precisely the union of the two hub classes and the actual U is precisely the union of the two matched peripheral classes. The selected induced graph really does delete exactly W_g. Every retained U degree is preserved exactly, and the gadget hub degrees decrease from L to t^183.

This differs fundamentally from the earlier generic deletion counterexample: here the discarded padding vertices fail the actual upper degree threshold A.

## 5. Retained mass and induced index

The source's retained matching lower bound is valid. In fact the induced gadget has a perfect matching in each block: match its t^75 hubs across to endpoints of t^75/2 U_g matching pairs and keep all remaining pairs. Therefore its exact fractional matching mass is (t^255+t^147)/2. The selected total is

\[
F'=F-t^{147}/2=(1-o(1))F.
\]

This strengthens the source's sufficient bound that at most t^147 mass is lost. It is not a correction.

After deletion the gadget's exact Randić formula is

\[
R(J'_t)=\frac{t^{330}}{\sqrt{(t^{75}+1)t^{183}}}
+\frac{t^{255}}{2(t^{75}+1)}.
\]

The first denominator has leading power (75+183)/2=129, so the first term is asymptotic to t^201. The second remains asymptotic to t^180/2. Consequently

\[
R(G')\sim t^{201},\qquad R(G')/R(G_t)\sim(2/3)t\longrightarrow\infty.
\]

The induced structural conclusions remain consistent: h=t^100+t^147=o(F'), m'~t^400~m, and its internal matching edges are O(t^300)=o(m'). The structural theorem merely gives a lower bound on the large R'; it never asserted an upper comparison with R.

## 6. Actual Gamma budget failure

For the disconnected construction there are no hub-internal edges. R_rest consists exactly of H_g-W_g edges, so

\[
R_{\rm rest}=t^{399}/\sqrt{t^{147}L}\sim t^{399/2}.
\]

Core hub degrees do not change and contribute zero to Gamma. Retained peripheral degrees are identical before and after deletion, so gadget inflation is exactly

\[
\Gamma=\frac{t^{330}}{\sqrt{t^{75}+1}}
\left(\frac1{\sqrt{t^{183}}}-\frac1{\sqrt L}\right)
\sim t^{201}.
\]

In particular R'-R=Gamma-R_rest exactly. Since F^(2/3)~2^(-2/3)t^200,

\[
\frac{\Gamma-R_{\rm rest}}{F^{2/3}}\sim2^{2/3}t\longrightarrow\infty.
\]

This directly falsifies Gamma<=R_rest+o(F^(2/3)) for the specified selection. It also falsifies the hoped-for R'<=R+o(F^(2/3)). The proved comparison retaining Gamma explicitly is entirely consistent with this failure and remains valid.

## 7. Connected modification

Adding one bridge from a core hub to a gadget hub makes the original graph connected. Both endpoints remain in H, all peripheral degrees and their neighbor sets are unchanged, and the bridge is retained in G'. The threshold decisions above are therefore unchanged for sufficiently large t.

The source's bound that fractional matching can increase by at most one is valid. More strongly it stays **exactly F**: combine weight 1/2 on every core vertex with the gadget cover from Section 2. The bridge has endpoint cover weights 1/2 and one, so this is still a feasible cover of total F. The old optimal matching remains feasible, proving equality. Thus no threshold constant changes at all. Similarly the selected graph retains the same fractional perfect matchings, giving the same F' by its order bound.

Original index changes are negligible: the affected core and gadget hub denominators change by relative O(t^(-300)) and O(t^(-252)), and the new bridge weight is O(t^(-276)). In the selected graph the affected hub denominator changes are relative O(t^(-300)) and O(t^(-183)), with new bridge weight O(t^(-483/2)). Each relative change tends to zero and affects only a subset of an already computed total index, so original R~(3/2)t^200 and selected R'~t^201 persist.

In the connected graph R_rest additionally includes the tiny hub-to-hub bridge contribution. Gamma on the core endpoint remains zero because it loses no neighbors; the one modified gadget hub does not change the leading t^201 inflation. Hence the actual Gamma-budget failure persists for connected original graphs. The selected induced graph need not be connected, which is not required by the reduction or structural theorem.

## Disposition

The mathematical negative result is accepted at the exact inspected hash: the fixed threshold and good-set rule can retain a negligible-matching-mass component whose hub degree collapse makes R'/R diverge, even on sequences with R/F^(2/3) tending to the known coefficient. The retained degrees and matching mass guarantees do not prevent this.

Discarding the entire gadget loses only o(F) mass and leaves the core, so this is a failure of this particular index-transfer strategy. No adaptive replacement has been proved by this example, and the unrestricted sharp Randić constant remains open. This review is not a publication-priority determination, external human peer review, or formal verification.
