# Historical mixed-edge proof and the optimal power

The stronger [constant-one proof](CONSTANT-ONE.md) supersedes the constants and open-status statements below. They are retained as the earlier checkpoint; the general constant one is now proved in that subsequent argument.

This improves the constants in the earlier [degree-threshold proof](UPPER-BOUND.md). For every finite simple graph, with m edges, ordinary Randić index R, adjacency rank r and matching number ν,

    ν² ≤ Rm,                  r² ≤ 4Rm,
    ν ≤ √2 R^(3/2),           r ≤ 2√2 R^(3/2).

Equivalently, R≥2^(−1/3)ν^(2/3) and R≥r^(2/3)/2. The exponent 3/2 is optimal by the families in STRONGER-RESULT.md. The best coefficient in the general rank bound is not determined. The arguments passed two independent agent audits; novelty and priority remain unconfirmed.

## 1. A general weighted-edge inequality

Let z_e≥0 be weights on graph edges with incident sum at most one at every vertex. Thus z_e≤1. Write F=Σ_e z_e and w_uv=1/√(d_ud_v). Weighted Cauchy–Schwarz and AM–GM give

    F² ≤ (Σ z_e w_e)(Σ z_e/w_e),
    Σ z_e w_e ≤ R,
    Σ z_uv√(d_ud_v) ≤ (1/2)Σ_v d_v (Σ_{e incident to v} z_e) ≤ m.

Consequently F²≤Rm. Taking the indicator weights of a maximum matching proves ν²≤Rm. All degrees are degrees in the original graph, and isolated vertices contribute nothing.

## 2. Rank supplies a certificate of mass r/2

The inequality r≤2ν_f is published prior art: Chen and Guo, *The nullity of a graph with fractional matching number*, Discrete Mathematics 345(8) (2022), 112919, [DOI](https://doi.org/10.1016/j.disc.2022.112919). The statement and attribution are explicit in [Wu and Lu 2025](https://arxiv.org/html/2507.04728v1). The following is a self-contained proof of this known ingredient.

For a real symmetric matrix of rank r, some principal r-by-r minor is nonsingular. One justification is the characteristic polynomial: the coefficient of x^(n−r) is, up to sign, the product of its nonzero eigenvalues, hence nonzero; it is also the signed sum of the principal minors of order r.

Choose such a minor A[S]. In its determinant expansion, some permutation term is nonzero. Since adjacency has zero diagonal, the permutation has no fixed points. It decomposes into cycles of length at least two supported on graph edges.

Assign half a unit to each directed traversal of each undirected edge. A transposition assigns weight one to its edge; a longer cycle assigns weight one-half to each cycle edge. Every vertex of S has incident weight exactly one, all other vertices have incident weight zero, and the total edge mass is r/2. This is a fractional matching, but no optimization theorem is needed.

Applying Section 1 gives r²/4≤Rm. This avoids the false shortcut r≤2ν: a triangle has rank3 and ν=1, whereas its three half-weight edges have mass3/2.

## 3. Eliminate the edge count

The classical self-contained argument in UPPER-BOUND.md gives m≤2R²: Rayleigh and Cauchy imply m≤Rρ, and the adjacency trace bound gives ρ²≤2m. Substitution gives ν≤√2R^(3/2) and r≤2√2R^(3/2). For an edgeless graph every quantity is zero; otherwise all divisions are by positive numbers.

The stronger classical Bollobás-Erdős edge bound m≤2R²−R gives the finite refinements ν²≤2R³−R² and r²≤8R³−4R² by the same substitution. See the manuscript's literature discussion. These strengthen the finite formulas without changing the exponent or establishing novelty.

## 4. Bipartite improvement

For a bipartite graph, the adjacency spectrum occurs in positive/negative pairs, so ρ²≤m. Thus m≤R² and

    ν ≤ R^(3/2),             r ≤ 2R^(3/2).

The coefficient one in the matching inequality is best possible on this class because K₂ has ν=R=1. This proves the suggested matching constant c=1 on bipartite graphs; it does not prove it on arbitrary graphs.

The exponent obstruction also persists for connected bipartite nonsingular graphs with perfect matchings. Take the bipartite double cover of the both-parts-matched family. Its matrix is [[0,A],[A,0]], so its rank is 2r; its ordinary Randić index is 2R because every edge is lifted twice with degrees preserved. The base graph is connected and contains a triangle, so the double cover is connected (the odd cycle allows switching lift parity). Nonsingularity and an explicit perfect matching lift as well. Doubling both quantities does not change the necessity of exponent 3/2.

## 5. Literature scope

Conjecture 9 of [Akbari et al., arXiv:2402.12884v2](https://arxiv.org/abs/2402.12884v2) asks for some constant c>0 in R≥cν^(2/3). The argument implies that statement with c=2^(−1/3). The same paper suggests c=1; the general case of that stronger value is not established here. The classical graph operations, spectral ingredients, and weighted inequalities must not be confused with an established novelty claim for their combination. A bounded search did not settle subsequent publication history.
