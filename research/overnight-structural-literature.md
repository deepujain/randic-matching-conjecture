# Literature audit: structural Randić asymptotics and partition bounds

Date: 28 November 2026 UTC. Role: independent AI literature referee. Scope: the finite partition inequality, sharp asymptotic coefficient under a small-hub cross-edge hypothesis, and clique-number consequence in `research/overnight-asymptotic-next.md`. No numerical experiments, core edits, publication, or further delegation.

Inspected current source SHA-256: `d3d24c6a02f6dfb5ebbcc6566f6ab087d8899cfe5f39f8a8c94c34252a8017ee`. Inspected independent mathematical report `research/overnight-structural-review.md`, SHA-256 `8a56b6f0abdbfe8c6c4eb8a18c37bf685198a7cf0b916e5896f6e478ffeb8d50`. That report records a mathematical PASS for its earlier source hash; the subsequent source change from “incidence” to “biadjacency” terminology is noted in the research history. This literature audit does not replace proof review.

## Verdict

**Retain as a precise restricted theorem and supporting finite lemma. No direct duplicate was located in this focused round; priority remains unresolved.** The result is not a solution of the unrestricted sharp asymptotic problem. The partition hypothesis must stay explicit in the abstract, theorem, and visualization.

The strongest candidate contribution is the combination of fractional matching mass retained outside a small vertex set with the complementary weighted Cauchy estimate, producing a sharp leading coefficient for an entire specified structural regime. The clique-number formula is best presented as a corollary obtained by substituting a classical spectral bound, not as a newly discovered spectral method. Cauchy, AM–GM, matrix norm bounds, the spectral inequality, the rank bridge, and the graph constructions all retain prior attribution.

## What is being assessed

Write F for fractional matching number, m for edge count, and R for the ordinary edge Randić index. For a partition H,L let h=|H|, c=e(H,L), q=e(H)+e(L), and

\[
\alpha=\frac{e(L)+c/2}{m},\qquad
\beta=\min\left\{2,\frac{(\sqrt c+\sqrt{2q})^2}{m}\right\}.
\]

The finite candidate, for F>h, is

\[
R+2\sqrt{\alpha/\beta}\sqrt R
\ge\frac{3(F-h)^{2/3}}{2^{2/3}(\alpha\beta)^{1/3}}.
\]

When F tends to infinity, h=o(F), q=o(m), it gives

\[
R\ge\left(\frac3{2^{1/3}}-o(1)\right)F^{2/3}.
\]

In rank language, under the corresponding h=o(r) hypothesis, the coefficient is 3/2. Both coefficients are attained by previously known construction patterns. Sharpness is inside the stated regime; no reduction of all extremal graphs to that regime is established.

## Primary comparisons and exact overlap

### 1. Akbari et al. 2024: the closest extremal problem and sharpness family

[Akbari, Ghasemi Nezhad, Ghazizadeh, Haslegrave and Tohidi, *Lower bounds for the Randić index in terms of matching number*, arXiv:2402.12884v2](https://arxiv.org/html/2402.12884v2), Sections 4–5, freshly inspected for the structural comparison.

Proposition 7 already constructs generalized windmills with leading coefficient \((3/2)2^{2/3}\) relative to maximum matching to power 2/3. Theorem 8 gives coefficient 3/2, with an error term, for nearly-perfect matchings. Its final remark explicitly identifies the factor \(2^{2/3}\) gap and discusses exceptional matching edges and their neighbors as the obstacle. Thus both the target constant and the qualitative high-/low-degree obstruction are prior art. Theorem 5 also partitions by a degree threshold for sparse hereditary classes. Neither the finite fractional partition inequality nor the stated cross-edge structural theorem was found there. The new branch addresses a restricted regime with the stronger coefficient and allows fractional matching mass; it must not be advertised as originating the asymptotic extremal problem or the windmill family.

### 2. Favaron–Mahéo–Saclé and Elphick–Wocjan: spectral and power-mean machinery is established

[Elphick and Wocjan, *Bounds and power means for the general Randić index*, arXiv:1508.07950](https://arxiv.org/pdf/1508.07950), full ten-page searchable PDF inspected, gives the spectral family \(R_a\ge m\rho^{2a}\) for a<0 and attributes the ordinary \(R\ge m/\rho\) premise and \(\sum_E\sqrt{d_ud_v}\le m\rho\) to Favaron et al. Its references identify *Some eigenvalue properties in graphs (conjectures of Graffiti II)*, Discrete Math. 111 (1993), 197–220. The paper also explicitly applies clique spectral bounds to Randić indices. No occurrence of “matching” was found in the PDF. This is substantial method overlap, but no direct matching-partition theorem was identified.

The team's earlier primary inspection of [Favaron, Mahéo and Saclé, *The Randić index and other Graffiti parameters of graphs*, MATCH 47 (2003), 7–23](https://match.pmf.kg.ac.rs/electronic_versions/Match47/match47_7-23.pdf), recorded in `research/NOVELTY-AUDIT-DECISION.md`, already establishes the both-parts-matched complete-bipartite construction pattern and further classical inequalities. This round does not claim a second independent page-image inspection of that construction. The 1993 spectral attribution and the 2003 construction citation refer to distinct publications.

### 3. Nikiforov 2002: exact clique spectral premise

[Nikiforov, *Some Inequalities for the Largest Eigenvalue of a Graph*, Combinatorics, Probability and Computing 11 (2002), 179–189](https://doi.org/10.1017/S0963548301004928). Publisher abstract/metadata inspected; full article requires access. The exact inequality

\[
\rho^2\le 2m(1-1/\omega)
\]

is explicitly reproduced and attributed to this source in the accessible Elphick–Wocjan primary preprint. Hence it should receive direct attribution to Nikiforov, alongside any self-contained Motzkin–Straus proof supplied in the manuscript.

Substituting it into a new matching lemma may yield a new corollary, but the spectral substitution itself and use of clique number to improve Randić bounds are established. The current candidate corollary is

\[
R+\sqrt{\frac{2\omega}{\omega-1}}\sqrt R
\ge\frac32\left(\frac\omega{\omega-1}\right)^{1/3}F^{2/3}.
\]

No direct duplicate of this fractional matching statement was identified.

### 4. Zhou–Vukičević 2009: Motzkin–Straus already used for general Randić indices

[Zhou and Vukičević, *On General Randić and General Zeroth-Order Randić Indices*, MATCH 62 (2009), 189–196](https://match.pmf.kg.ac.rs/electronic_versions/Match62/n1/match62n1_189-196.pdf), official eight-page PDF inspected. Theorem 1 uses Motzkin–Straus to relate an edge degree-product sum to the square of a vertex degree-power sum with a clique-number factor. There was no searchable matching occurrence. Formula extraction is degraded, so this report does not transcribe all inequalities from it. It establishes further clear method precedent, not a demonstrated duplicate of the structural result.

### 5. Wali–Qian–Shi 2024: a deceptively close generic title, but the wrong hypothesis and direction

[Wali, Qian and Shi, *Extremal Graphs for Vertex–Degree–Based Indices with Given Matching Number*, MATCH 91 (2024), 499–512](https://match.pmf.kg.ac.rs/electronic_versions/Match91/n2/match91n2_499-512.pdf), official primary PDF inspected, especially Property P and Theorem 2.

The generic function must be nondecreasing in each degree argument; the result maximizes the index for given ordinary matching and order. For ordinary Randić weight f(x,y)=(xy)^(-1/2), its first partial derivative is negative, so Property P fails. Thus its main theorem cannot simply be applied to duplicate the present lower bound. This is a checked exclusion rather than a title-based dismissal.

### 6. Near-bipartite and other matching literature

[Chen, Wu and Deng, *The Extremal Values of Some Monotonic Topological Indices in Graphs with Given Vertex Bipartiteness*, MATCH 78 (2017), 103–120](https://match.pmf.kg.ac.rs/electronic_versions/Match78/n1/match78n1_103-120.pdf), primary PDF inspected. It requires monotonicity under adding edges; its Randić-named application is **zeroth-order** Randić, a different invariant. Vertex bipartiteness counts vertices whose removal makes the graph bipartite, also different from the candidate's edge-count partition condition. No direct structural duplicate was found.

[Chen, Wu and Deng, *The extremal values of some topological indices in bipartite graphs with a given matching number*, Applied Mathematics and Computation 280 (2016), 103–109](https://doi.org/10.1016/j.amc.2016.01.042), publisher abstract inspected. Its explicit framework also assumes edge-addition monotonicity. Full text was not inspected here; no theorem from it is used to assert novelty or duplication.

[Liu, *On Randić index and the matching number*, Ars Combinatoria 117 (2014)](https://combinatorialpress.com/article/ars/Volume%20117/volume-117-paper-36.pdf), indexed publisher full-text passages inspected. The main target is an upper bound on R minus matching number for selected classes, not the lower asymptotic structural theorem. Direct PDF text extraction returned no readable lines, so the indexed passages, rather than an entire-paper review, support this comparison.

[Liu, Nan, O and Zheng, *A sharp Randić bound for König–Egerváry graphs and a conjecture of Aouchiche, Hansen, and Zheng*, arXiv:2607.23918v2](https://arxiv.org/html/2607.23918v2), already audited in earlier reports and freshly reopened for direction confirmation, concerns upper bounds and maximization of R minus matching. It supplies no identified duplicate of the current lower-bound branch. This round makes no new claim about the correctness of its concluding problem list.

## Where novelty could still lie, and where it does not

The finite parameter lemma has standard analytic ingredients: split Cauchy with complementary weights, the known spectral degree-product estimate, and a one-variable AM–GM minimization. I found no evidence warranting novelty for these techniques in themselves. The candidate theorem's potentially new content is their fractional-matching application with retained mass at least F-h, original degrees kept intact, and a uniform quantitative partition bound.

It is useful that complementary weights account for two edge populations at once. Merely combining the separate estimates R>=f²/(alpha m) and R>=sqrt(m/beta) takes a maximum, not their sum, and does not recover the displayed coefficient. The report's complementary split supplies that missing joint accounting. This explains the mathematical content without pretending Cauchy itself is new.

The matrix estimate rho<=sqrt(c)+sqrt(2q) is a direct operator-norm triangle/Frobenius calculation. The loss of at most h matching mass on deleting incident weights is also elementary. No separate priority claim should be made for either elementary step. Likewise, the neighborhood row-sum bound is a standard spectral technique; the precise edge-count identity is a counting observation. These are ingredients/corollaries, not independent headline discoveries.

## Access limitations and unfinished citation coverage

- [Swartz and Vetrík, *Survey on the general Randić index: extremal results and bounds*, Rocky Mountain J. Math. 52 (2022), 1177–1203](https://doi.org/10.1216/rmj.2022.52.1177): DOI opening failed; Project Euclid returned an iframe without content and its download route was inaccessible. Indexed bibliographic/abstract data identified this lead, but full contents were **not cleared**.
- [Ali, Gutman and Furtula, *Extremal Results on Bond Incident Degree Indices of Graphs: A Survey*, Aequationes Math. 100 (2026), article 66](https://link.springer.com/article/10.1007/s00010-026-01306-5): publisher abstract and bibliography accessible; article body subscription-only. Bibliography produced the checked Wali and Chen leads. No purchase, contact or access bypass attempted.
- The 2018 Ali et al. 80-page survey encountered in search is *Sum of Powers of the Degrees of Graphs*, primarily zeroth-order indices. It is not an ordinary-Randić survey and was excluded as a direct theorem comparison.
- No comprehensive citation database, nonindexed manuscript search, or all-language review was completed. Search misses are not evidence of established priority. Generic weighted graph-index inequalities remain a possible indirect-overlap risk.

## Search log

This round followed new leads from the structural hypotheses, clique factor, spectral premise, and generic matching-index literature. Reopening Akbari and the recent upper-bound paper was for these new structural comparisons, not a new claim that repeating a search increases novelty confidence.

```text
"Randic" "fractional matching" spectral radius partition
"Randić" "matching number" "clique number"
"Randić" "asymptotic" "windmill"
"Randić" "almost bipartite" matching
"Randić" "vertex partition" "matching"
"Randić" "Motzkin" "matching"
"Randić" "fractional matching" "Cauchy"
"Randic index" "almost bipartite"
"Randić index" "stability" "matching"
"Randić" "3/2" "rank"
"Randic" "Motzkin-Straus"
"Randić index" "bipartite" "two-thirds"
"Randić index" "small" "hubs"
"Randić index" "clique number" "lower bound"
"Bounds and power means for the general Randic index" arxiv
"On General Randić and General Zeroth" pdf
"Strengthening Turan" "Randic" Elphick pdf
Nikiforov 2002 clique spectral radius 2m omega walks eigenvalues edges
"Randic" "matching" "spectral" "partition" lower
"Randić" "matching" "3" "2^(2/3)"
"Randić index" "matching" "hub"
"Randić" "matching" "partition" "asymptotic"
"Randic index" "fractional" "mass"
"Randić" "clique" "matching number" "lower"
"Randic" "matching" "bipartization"
"Randić" "matching" "small vertex cover"
"Randić" "near bipartite"
"Randic index" "bipartite" "perturbation"
"Survey on the general Randić index: extremal results and bounds" pdf
"Randić index" "complementary" inequality matching
"Randic" "fractional matching" "partition"
"Randić index" "edge partition" lower bound spectral
"Swartz" "Vetrík" "1177" pdf
"Extremal Results on Bond Incident Degree Indices of Graphs" pdf
"Randić" "partition" "fractional matching number"
"Randić" "matching" "2.381"
"The extremal values of some topological indices in bipartite graphs with a given matching number" Randic
"Randić" "cross edges" lower bound
"Randić" "fractional" "Cauchy-Schwarz" matching
"Randic" "asymptotic" "matching" "sharp" -site:researchgate.net -site:scirate.com -site:arxiv.symmetricfunctions.com -site:www.arxiv.symmetricfunctions.com
"Randić" "matching number" "omega"
"Randić" "matching" "spectral radius" "2/3"
"Randić" "fractional matching" "lower" "partition"
"Randic" "Frobenius" "matching"
"On Randić index and the matching number" "Theorem"
site:combinatorialpress.com/article/ars/Volume%20117/volume-117-paper-36.pdf "lower"
site:combinatorialpress.com/article/ars/Volume%20117/volume-117-paper-36.pdf "2.1"
```

Generated AI traces and search-engine dates were not used to establish theorem validity or priority. No direct duplicate was identified, but the remaining access/citation gaps prevent a “first” claim.

## Recommended disposition

Include the independently checked finite theorem and structural asymptotic result with modest positioning. State the sharp constant only under the partition hypotheses, cite the known families, attribute Nikiforov and the spectral Randić machinery explicitly, and retain the absence of a global structural reduction as the main open gap. Keep the clique formula as a concise corollary. This is plausible short-note material; it is not evidence of a major universal asymptotic solution, broad application, external peer review, or award-level impact.
