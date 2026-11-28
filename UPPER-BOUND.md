# A universal bound with the optimal power exponent

Current uniform bounds are ν≤R^(3/2) and rank(A)≤2R^(3/2), proved in [CONSTANT-ONE.md](CONSTANT-ONE.md). The [claim ledger](CLAIMS.md) and [current paper](output/pdf/manuscript.pdf) give the stronger asymptotic conclusions; earlier bounds discussed below retain their historical scope.

Historical first upper-bound argument. [FRACTIONAL-BOUND.md](FRACTIONAL-BOUND.md) improves the constants to ν≤√2R^(3/2) and r≤2√2R^(3/2), using a shorter weighted-edge argument. The degree-threshold proof below remains valid.

For any finite simple graph with at least one edge, let R be its ordinary Randić index, r its real adjacency rank, and ν its maximum matching size. Then

    ν ≤ 4 R^(3/2),             r ≤ 8 R^(3/2).

The power exponent 3/2 in the rank bound cannot be lowered, even among connected graphs with nonsingular adjacency matrices and an explicit perfect matching. The constant 8 is not claimed optimal. Isolated vertices may be removed and do not affect these quantities.

Status: independently reviewed mathematical argument. Publication priority and whether this exact consequence has appeared before are unconfirmed. The argument implies the constant-existence statement of Conjecture 9 in the inspected 2024 paper; it does not prove its stronger suggested constant c=1.

## 1. Bound the number of edges using R

Let m>0 be the number of edges and ρ the adjacency spectral radius. Put x_v=√d_v, and S=Σ_{uv∈E}√(d_ud_v). Then xᵀx=2m and xᵀAx=2S. Rayleigh's inequality yields S≤mρ. Cauchy–Schwarz gives

    m² ≤ (Σ 1/√(d_ud_v)) (Σ √(d_ud_v)) = R S ≤ R mρ.

Thus m≤Rρ. Since ρ²≤tr(A²)=2m, dividing and squaring positive quantities gives

    m ≤ 2R².

These classical inequalities are sufficient. The stronger published Bollobás–Erdős bound implies m≤2R²−R, but is not needed here.

## 2. Split vertices at a degree threshold

For any real D>0, define H={v:d_v>D}, h=|H|, and L=V\H. Let ℓ be the number of edges with both endpoints in L. The degree sum and the contribution of these low-degree edges give

    h ≤ 2m/D ≤ 4R²/D,             ℓ ≤ D R.

The second inequality uses actual degrees in G, not degrees in the induced subgraph: each low-low edge contributes at least 1/D to R.

Any matching has at most h edges touching H and at most ℓ other edges. Therefore

    ν ≤ h+ℓ ≤ 4R²/D + DR.

For adjacency rank, delete the h high-degree rows and columns. Each row or column deletion reduces rank by at most one, giving

    r ≤ 2h + rank(A[L]).

The matrix A[L] is a sum of ℓ single-edge adjacency matrices, each of rank two, so rank(A[L])≤2ℓ. Consequently

    r ≤ 2(h+ℓ) ≤ 8R²/D + 2DR.

Set D=2√R. Both displayed bounds follow. A real threshold is legitimate; no integrality or regularity assumption is needed.

## 3. Optimal exponent

The both-parts-matched family in [STRONGER-RESULT.md](STRONGER-RESULT.md), with odd t≥3 and part sizes t³−1 and t−1, is connected, has a perfect matching, and has nonsingular adjacency. Its exact parameters satisfy

    r = t³+t−2,              R/t² → 3/2.

For every fixed C>0 and 0≤p<3/2, r/R^p tends to infinity. Thus no universal bound r≤C R^p is possible with a smaller power. The upper and lower results establish the optimal power exponent, not the best multiplicative constant and not a novelty claim.

## 4. Relation to the literature

[Akbari et al., *Lower bounds for the Randić index in terms of matching number*, arXiv:2402.12884v2 (2024), Conjecture 9](https://arxiv.org/html/2402.12884v2) asks whether R≥cν^(2/3) for some absolute c>0. The argument above implies this with c=4^(−2/3). The paper additionally suggests c=1; this stronger suggestion is not established here. The 2024 generalized-windmill construction is credited in the lower-bound obstruction. Subsequent resolution history remains a separate literature question.

Classical ingredient: [Bollobás and Erdős, *Graphs of extremal weights*, Ars Combinatoria 50 (1998), 225–233](https://combinatorialpress.com/article/ars/Volume%20050/volume-50-paper-18.pdf), Theorem 5, provides a stronger edge-count inequality. The proof here derives the sufficient weaker inequality directly to keep the deduction self-contained.
