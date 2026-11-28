# Harmonic-index theorem: focused literature audit

Audit: 2026-11-28 UTC. Role: AI literature referee, independent of the proof author. This report assesses overlap and positioning, not certified priority. No numerical search, core implementation, or publication performed in this assignment.

## Verdict

**Retain as a serious candidate mathematical result; novelty remains unconfirmed.** I did not locate a direct predecessor for the proposed general inequality

\[
\nu_f(G)\le \frac{\lceil H(G)\rceil(\lceil H(G)\rceil+1)}2,
\qquad H(G)=\sum_{uv\in E(G)}\frac2{d(u)+d(v)}.
\]

The fractional matching number here is the maximum feasible edge mass with incident mass at most one. This is substantially different from the saturation number, the minimum size of a maximal matching. Searches return many papers about the latter; treating them as the former would produce a false novelty comparison.

Conditional on independent mathematical acceptance of the proof, the general square-root growth rate is worth documenting. This audit does not establish that the ceiling constant is optimal, nor that the theorem is the first such bound. It is a focused search, not an exhaustive MathSciNet/zbMATH citation audit.

## Closest primary literature

### Gupta, 2026: saturation versus harmonic index

Chakshu Gupta, *Sharp bounds between the saturation number and the harmonic index*, [arXiv:2606.15761](https://arxiv.org/html/2606.15761), inspected HTML v3, June 18, 2026. Earlier title: *The saturation number is not bounded by the harmonic index*.

The parameter is explicitly minimum maximal matching size \(\mu^*\), not maximum matching \(\nu\) or fractional matching \(\nu_f\). The paper gives linear tree bounds and the general inequality \(H<4\mu^*\), which bounds saturation from below in terms of H, rather than above. It also describes the generalized windmill family and its exact harmonic index. No general square-root ceiling bound for maximum or fractional matching was found in the inspected text. Its introduction points to tree/unicyclic work on maximum matching. This is relevant context, not a theorem settling the present candidate.

### Bıyıkoğlu, 2026: the windmill family is prior art

Türker Bıyıkoğlu, *A Note on the TxGraffiti Conjecture about Harmonic Index and Minimum Maximal Matching Number*, MATCH 96 (2026), 1097–1099, [DOI](https://doi.org/10.46793/match.96-3.28425), [official full text](https://match.pmf.kg.ac.rs/electronic_versions/Match96/n3/match96n3_1097-1099.pdf). All three pages inspected.

The published construction is the join of \(kK_2\) with an independent t-vertex set. The paper gives

\[
H=\frac{k}{t+1}+\frac{4kt}{2k+t+1},\qquad \mu^*=k.
\]

Thus this graph construction and harmonic formula must be attributed. The source disproves a linear saturation conjecture; it does not state the proposed general fractional-matching bound.

Our inference from that published formula: taking \(t\sim\sqrt{k/2}\) gives \(H\sim2\sqrt{2k}\). Since \(k\le\nu\le\nu_f\le k+t/2\), both maximum and fractional matching are asymptotic to k. Therefore no universal lower bound \(H\ge c\nu_f^p\) with fixed c>0 can have p>1/2. This proves exponent obstruction, **not** optimality of the candidate's leading coefficient. The candidate implies \(H\ge\sqrt{2\nu_f}-O(1)\), leaving a factor-two asymptotic coefficient gap against this family.

### Ali–Zhong–Gutman survey, 2019

Akbar Ali, Lingping Zhong, Ivan Gutman, *Harmonic Index and its Generalizations: Extremal Results and Bounds*, MATCH 81 (2019), 249–311, [official 63-page PDF](https://match.pmf.kg.ac.rs/electronic_versions/Match81/n2/match81n2_249-311.pdf).

Inspected general harmonic bounds, matching-related search hits, and bibliography. Its matching references concern trees, unicyclic/bicyclic graphs, or other sum-connectivity exponents. Text searches for “fractional” and “vertex cover” found no matches. Familiar inequalities include H<=R and bounds involving order, size, degrees, chromatic number, and other indices. None of the inspected statements supplied the proposed general ceiling bound. This survey predates the recent saturation papers and cannot settle present priority by itself.

### Restricted graph classes

- Jianbo Lv and Jianxi Li, *On the harmonic index and the matching number of a tree*, Ars Combinatoria 116 (2014), 407–416, [official PDF](https://combinatorialpress.com/article/ars/Volume%20116/volume-116-paper-33.pdf). Publisher indexed abstract was readable, but PDF text extraction returned no lines. The stated problem is trees with prescribed or perfect matching.
- Jian-Bo Lv, Jianxi Li, Wai Chee Shiu, *The harmonic index of unicyclic graphs with given matching number*, Kragujevac J. Math. 38 (2014), 173–183, [official PDF](https://imi.pmf.kg.ac.rs/kjm/pub/1404048122358_13_the_harmonic_index_of_unicyclic_graphs_with_given_matching_number.pdf). Identified primary abstract and indexed full-text passages; restricted to unicyclic graphs.
- M. K. Jamil and I. Tomescu, *Minimum general sum-connectivity index of trees and unicyclic graphs having a given matching number*, Discrete Applied Mathematics 222 (2017), 143–150, [DOI](https://doi.org/10.1016/j.dam.2017.01.020). Publisher abstract inspected. Its tree result includes harmonic index; this is not an all-graphs theorem.
- Lingping Zhong, *The harmonic index for unicyclic and bicyclic graphs with given matching number*, Miskolc Math. Notes 16 (2015), 587–605. Identified in the official 2019 survey; full primary paper not inspected in this bounded round.

### Generic index inequalities and remaining overlap risk

José M. Rodríguez and José M. Sigarreta, *New Results on the Harmonic Index and Its Generalizations*, MATCH 78 (2017), 387–404, [official full text](https://match.pmf.kg.ac.rs/electronic_versions/Match78/n2/match78n2_387-404.pdf). Inspected definitions, opening inequalities and matching text hits. It compares degree-based indices; the matching occurrence found was a restricted-class reference. No direct duplicate identified.

Dazhi Lin and Tao Wang, *A simplified graph parameter and its relationship to the modified Randić index*, Discrete Applied Mathematics 371 (2025), 60–64, [DOI](https://doi.org/10.1016/j.dam.2025.03.030). Publisher indexed abstract gives a generic parameter bounded by twice a modified Randić index, hence by twice H. Its antecedent is Lin's *The Relation Between the Harmonic Index and Some Coloring Parameters*, [DOI](https://doi.org/10.1007/s40840-024-01662-y), covering coloring parameters. The full 2025 publisher page returned HTTP 403. **The generic axioms were not inspected, so indirect implication from this framework remains an explicit follow-up item.** A linear fractional-matching bound cannot hold on the published windmills; that alone does not exclude applying the framework to a nonlinear function of matching.

## Search record

Queries from this assignment, including the carried-over pre-compaction part, used combinations of:

```text
"harmonic index" "fractional matching"
"harmonic index" "matching number" "square"
"harmonic index" "matching number" "ceil"
"harmonic index" "matching" "sqrt"
"harmonic index" "matching number" "lower bound" -tree -unicyclic -saturation
"harmonic index" "fractional" matching lower bound
"harmonic index" "sqrt" "matching" -saturation
"harmonic index" "square root" graph matching
"harmonic index" "vertex cover" bound
"harmonic index" "independence number" lower bound
"harmonic index" "matching" "quadratic"
"harmonic index" "matching" "ceiling"
"Harmonic Index and its Generalizations" pdf Ali Zhong Gutman
"harmonic index" "matching" "H(G)" "2"
"harmonic index" "matching" "triangular"
"harmonic index" "fractional matching number"
"Harmonic Index and its Generalizations" "match.pmf"
"harmonic index" "matching" "sqrt(2"
"harmonic index" "matching" "H(G)" "quadratic"
"harmonic index" "matching" "ceil"
"Harmonic Index and its Generalizations: Extremal Results and Bounds"
Ali Zhong Gutman harmonic 2019 249 311 pdf
"harmonic index" "matching number" general graph bound
"harmonic index" "matching number" "square root"
"harmonic index" "matching" "degree sequence"
"harmonic index" "vertex cover" inequality
"A simplified graph parameter" Randić Lin harmonic pdf
"harmonic index" "fractional" "Lin"
"Dazhi Lin" "harmonic index" xi
"A simplified graph parameter" arxiv
"harmonic index" "parameter" "nine properties"
```

Some queries were repeated to refine retrieval after compaction; this list deduplicates exact repeats. Search snippets from AI traces, aggregators and generated answer datasets were excluded as evidence of theorem priority or mathematical validity. Search misses are not proof of novelty.

## Recommendation to the lead

Keep the theorem if independent proof review passes. Describe it as a proved general bound with literature priority still under review. Attribute the windmill example and exact harmonic formula, distinguish all three matching invariants, and say “optimal exponent” rather than “sharp inequality.” Before any submission, inspect the Lin–Wang axiomatic framework, follow citations of the survey and 2026 saturation paper, and commission human subject-expert review if possible. Nothing in this bounded audit justifies “never existed before,” “award-winning,” or a claim of external peer review.
