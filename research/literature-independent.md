# Independent prior-art audit: adjacency rank and ordinary Randić index

**Finding:** a 2024 primary source already gives a family from which a simple rank calculation shows that `rank(A)/R` is unbounded. In particular, coefficient 4 is false, not an unresolved barrier. The cited paper states the family and its ordinary Randić index; the adjacency-rank calculation and its application to these registry rows below are our deductions, not statements attributed to the authors. Separately, the clique-corona Randić formula in the baseline is already a published 2022 formula.

## Source and precise conventions

[Cazenave, *Lemmas and Conjectures in Spectral Graph Theory*, arXiv:2611.03879v1, Sections 1 and 8](https://arxiv.org/html/2611.03879v1) uses finite simple undirected connected graphs with at least two vertices, ordinary adjacency matrix `A`, its real rank, and ordinary Randić index `R=∑_{uv∈E}1/√(d_u d_v)` over unordered edges. The paper identifies its archive of generated conjectures; the repository's `data/source-rows.json`, extracted from the CRC-checked CSV entry described in `data/provenance.json`, records #1128 as `rank(A)≤R(1+2)`, #6055 as `rank(A)≤R+2R`, and #6072 as `rank(A)≤(2+√2)R`, all marked `ouverte` in that snapshot. #1128 and #6055 are algebraically identical. Registry rows #881, #1140, #7778 are all `rank(A)≤4R`. The partial archive and its snapshot status do not establish the registry's current live state or a priority claim.

## 2024 family: no universal constant

[Akbari, Ghasemi Nezhad, Ghazizadeh, Haslegrave and Tohidi, *Lower bounds for the Randić index in terms of matching number*, arXiv:2402.12884v2 (2024), Proposition 7 and its proof](https://arxiv.org/html/2402.12884v2) define `Wm(k,r)` as the complete bipartite graph with parts of sizes `t=2(k-r)` and `b=2r+1`, with a perfect matching added on the `t` side. They give the ordinary-index formula

    R = (k-r)/(2r+2) + (2r+1)·2(k-r)/√((2r+2)·2(k-r)),

and for `r=floor((k/4)^(1/3))` show `R=O(k^(2/3))`. Their focus is matching number, and they do not claim the rank result here.

Our direct inference: order the `t` matched vertices first and let `M` be their perfect-matching permutation matrix. The adjacency matrix is `[[M,J],[Jᵀ,0]]`. Since `M⁻¹=M` and `Jᵀ M J=t J_b`, the Schur complement is `−t J_b`, of rank 1. Thus `rank(A)=t+1=2(k-r)+1`. For the authors' parameter choice, this is `Θ(k)`, and hence `rank(A)/R=Ω(k^(1/3))`, unbounded. The graphs are simple and connected. This resolves *as a mathematical deduction from prior published construction* the possibility of any universal constant `c` in `rank(A)≤cR`, including 3, `2+√2`, and 4. No claim of a previously published direct resolution of these exact 2026 registry IDs is made.

A convenient exact asymptotic subfamily takes even integers `s≥2`, `t=s³` and `b=s−1` (so `r=(s−2)/2` and `k=(t/2)+r`). Its matching-side degree is `s` and hub degree is `s³`, giving `R=(3/2)s²−s` and `rank(A)=s³+1`. Thus, for any fixed `C>0` and `p<3/2`, the ratio `rank(A)/(C R^p)` tends to infinity. This exponent obstruction is a further deduction from the published family, not a general upper bound or an assertion of prior authorship of the rank statement. The paper’s proven matching-number asymptotics and its conjecture concern `R` versus matching number, not adjacency rank.

A fully explicit rational example is `Wm(103,3)`: 200 matched-side vertices, 7 independent hubs, 207 total. Here both degrees are 8 and 200 on their respective sides, 100 matching edges contribute `100/8`, and 1,400 cross edges contribute `1400/40`; hence `R=95/2`, while `rank(A)=201`. Consequently `rank(A)−4R=11>0`. This is also a counterexample to #1128, #6055 and #6072. It is an inference from the authors' family, not a claim that the paper stated this witness or the rank relation, and it is not asserted to be smallest.

## Clique-corona formula is prior art

[Khalid, Kausar, Munir, Gulistan, Al-Shamiri and Lamoudan, *Topological Indices of Families of Bistar and Corona Product of Graphs*, Journal of Mathematics 2022, Theorem 6](https://doi.org/10.1155/2022/3567824) explicitly states for `K_m∘overline(K_n)` the ordinary index

    R = mn/√(m+n−1) + m(m−1)/(2(m+n−1)).

The [accessible paper PDF](https://pdfs.semanticscholar.org/f319/548e5bf7f2edf20b2661f6967c6e16b0c648.pdf) identifies the family and formula in its Theorem 6. Setting `n=1` gives the baseline's exact `(m−1)/2+√m`. The block inverse and numerical threshold in the repository are elementary deductions; this audit did not find a source claiming those exact registry-ID counterexamples and does not establish that none exists. The named family and index formula themselves should not be presented as new.

## Nearby results and distinctions

- [Akbari et al., Theorem 8](https://arxiv.org/html/2402.12884v2) prove `R≥(3/2)k^(2/3)−√(k/2)` for a nearly-perfect matching of size `k`, and Conjecture 9 proposes a `c k^(2/3)` bound for arbitrary matching number. These are matching-number statements, not general adjacency-rank theorems; the rank inference above is supplied separately.
- [Arizmendi and Huerta, *Energy of a graph and Randić index of subgraphs*](https://arxiv.org/abs/2406.03561), states ordinary graph energy `E(G)≥2R(H)` for subgraphs `H`. It generalizes the known `E(G)≥2R(G)`. Its inequality direction does not imply an upper bound `rank(A)≤cR`.
- [Cruz, Monsalve and Rada, *Randić energy of digraphs*](https://pmc.ncbi.nlm.nih.gov/articles/PMC9706173/) distinguish Randić energy from the ordinary edge-sum index; their `E_R(G)≤rank(A)` is a statement about the nuclear norm of the normalized Randić matrix, not the desired inequality for `R(G)`.

## Practical next target and limits

Do not pursue a universal coefficient-4 proof. If further research is warranted, sharpen the growth rate or structural assumptions for the smallest possible ordinary index at a given **adjacency rank**, explicitly distinguishing it from the existing matching-number conjecture; alternatively seek a genuinely smaller exact witness for the registry. Any priority or novelty claim needs a broader search and exact source-version check. Searches for the registry IDs and rank/index terms are noisy; failure to find an exact indexed resolution is not evidence of novelty. The 2024 primary-source construction and 2022 exact index formula above are direct prior art, whereas the displayed rank inference is this audit's calculation.

## Follow-up: degree-split bound and matching conjecture

[Bollobás and Erdős, *Graphs of Extremal Weights* (1998), Theorem 5 and the immediately following Randić specialization](https://combinatorialpress.com/article/ars/Volume%20050/volume-50-paper-18.pdf) is an accessible **primary source** for the exact ordinary-index premise: for `m>0`, `R≥2m/(√(8m+1)−1)=(√(8m+1)+1)/4`. Hence `m≤2R²−R≤2R²`. The paper itself separately treats graphs with isolated vertices; isolated vertices have no effect on `R`, adjacency rank or matching number.

I checked the following submitted derivation independently as an algebraic argument, not as a published attribution. Choose a real `D>0` and partition vertices into `H={v:d(v)>D}` and `L=V\H`. By degree sum, `|H|≤2m/D≤4R²/D`. Each edge induced by `L` has Randić weight at least `1/D`, so `e(L)≤DR`. A matching contains at most `|H|` edges meeting `H` and at most `e(L)` other edges; therefore `ν≤4R²/D+DR`. For the adjacency block matrix, the blocks supported in rows and columns of `H` have combined rank at most `2|H|`, and the induced `L` block has rank at most `2e(L)` because each edge contributes a rank-two matrix. Thus `rank(A)≤8R²/D+2DR`. Setting `D=2√R` yields

    ν ≤ 4 R^(3/2),         rank(A) ≤ 8 R^(3/2),

for `R>0`; the edgeless case has both rank and matching number zero. Thus this argument, if independently validated, implies `R≥4^(−2/3)ν^(2/3)` for all finite simple graphs. Its exponent matches the asymptotic obstruction in the 2024 generalized-windmill family above. The matching conclusion would satisfy the literal existence-of-some-`c>0` statement of [Akbari et al., Conjecture 9](https://arxiv.org/html/2402.12884v2); it does **not** prove the authors' stronger suggested constant `c=1` or the sharp asymptotic constant. It also does not turn their nearly-perfect-matching theorem into a theorem about arbitrary graphs with the same constant.

The bounded searches for the exact exponent, the authors, and later resolution exposed the 2024 preprint and a [secondary problem entry](https://probxiv.com/?page=3&sort=title&tag=math.CO) listing the existence claim as open; neither is proof that no subsequent resolution or earlier equivalent argument exists. The 1998 premise is primary-source verified; the high/low rank and matching consequences are an independently checked derivation here and require further mathematical review and a broader citation check before any priority or resolution claim.
