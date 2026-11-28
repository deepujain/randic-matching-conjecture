# No fixed rank–Randić coefficient, even with nonsingular adjacency

Current uniform bounds are ν≤R^(3/2) and rank(A)≤2R^(3/2), proved in [CONSTANT-ONE.md](CONSTANT-ONE.md). The [claim ledger](CLAIMS.md) and [current paper](output/pdf/manuscript.pdf) give the stronger asymptotic conclusions; earlier bounds discussed below retain their historical scope.

This supersedes the initial coefficient-below-four obstruction in `PROOF.md`. It refutes coefficient four too. Mathematical arguments were reviewed by a separate agent; no proof-assistant verification, external referee acceptance, or novelty claim is asserted.

## Main statement

For every real constant C>0 there is a finite simple connected graph G with nonsingular ordinary adjacency matrix for which

    rank(A(G)) > C R(G).

More strongly, for every C>0 and real 0≤p<3/2, such a graph can be chosen with an explicit perfect matching and

    rank(A(G)) > C R(G)^p.

Here R is the ordinary Randić edge sum, not Randić energy. The subsequent [weighted-edge argument](FRACTIONAL-BOUND.md) proves the complementary universal upper bound rank(A)≤2√2R^(3/2).

## Family 1: a published generalized windmill

Start with K_{a,b}, where a is even, and add a perfect matching on the a-side. Its adjacency matrix is

    [ P  J ]
    [ Jᵀ 0 ],

where P is the matching permutation and J is the all-ones a-by-b matrix. Since P²=I and P1=1, the Schur complement is −aJ_b, with rank one. Thus rank(A)=a+1. Degrees on the two sides are b+1 and a, giving

    R = a/[2(b+1)] + ab/√(a(b+1)).

This is the generalized-windmill construction from [Akbari et al. (2024), Proposition 7](https://arxiv.org/html/2402.12884v2). The construction and R formula are prior art; the rank calculation and registry application here are deductions from it.

For a=144,b=3 there are 147 vertices and 504 edges, rank(A)=145, and R=18+18=36. Therefore rank(A)−4R=1. The graph is singular, with nullity two. A smaller radical example within this family has a=140,b=3: rank−4R=71−12√35>0 because 71²−144·35=1. No global minimum-order claim is made.

Taking even s≥2, a=s³,b=s−1, gives rank=s³+1 and R=3s²/2−s. Consequently rank/R is unbounded, and rank/R^p tends to infinity for every 0≤p<3/2.

## Family 2: match both parts to obtain full rank

The construction pattern is published prior art: Favaron, Mahéo and Saclé, [MATCH 47 (2003), printed p.14](https://match.pmf.kg.ac.rs/electronic_versions/Match47/match47_7-23.pdf), use K_(3q,2q) with matchings inside both classes. The rank certificate and parameter sequence below are deductions here; this is not a new graph operation.

Take even a,b≥2 and add a perfect matching in **each** part of K_{a,b}. Its adjacency matrix is

    A = [ P  J ]
        [ Jᵀ Q ],

with matching permutations P and Q. The Schur complement of P is Q−aJ_b. On the all-ones vector this has eigenvalue 1−ab, and on its orthogonal complement it agrees with Q, whose eigenvalues are ±1. Thus A is nonsingular, and rank(A)=a+b. The union of the two internal matchings is an explicit perfect matching of the entire graph.

An equivalent integer certificate avoids spectral language. Put d=ab−1 and

    C = [ dP − bJ_a      J   ]
        [     Jᵀ    dQ − aJ_b ].

Block multiplication gives AC=dI. Since d>0, A is invertible.

The ordinary index is

    R = a/[2(b+1)] + b/[2(a+1)] + ab/√((a+1)(b+1)).

For odd t≥3, choose a=t³−1 and b=t−1; both are even, and √((a+1)(b+1))=t². Then

    rank = t³+t−2,
    R = 3t²/2 − t − 3/(2t) + 3/(2t²) − 1/(2t³).

In particular rank/t³→1 and R/t²→3/2. Hence rank/R^p is asymptotic to (2/3)^p t^(3−2p), which tends to infinity whenever 0≤p<3/2. This proves the main statement. Together with FRACTIONAL-BOUND.md, it establishes the optimal power exponent 3/2. The nonsingular modification is a direct extension of a classical construction; its novelty is not established.

A convenient rational full-rank witness is a=168,b=8. It has 176 vertices, 1,432 edges, rank176 and

    R = 168/18 + 8/338 + 1344/39 = 22216/507,
    rank − 4R = 368/507 > 0.

## Family 3: an independent full-rank route

Start with H=K_{a,b} and attach a private leaf to every vertex. If B is the adjacency matrix of H, then [[B,I],[I,0]] is invertible with inverse [[0,I],[I,−B]]. Thus rank=2(a+b), while

    R = ab/√((a+1)(b+1)) + a/√(b+1) + b/√(a+1).

Fix a=m²−1, m≥2, and let b grow. Then rank/b→2 and R/b→1/m, so rank/R→2m. Since m is arbitrary, this is a second proof that no fixed coefficient works, even for nonsingular adjacency matrices. It does not by itself establish the stronger exponent obstruction above.

For a=8,b=224: rank464, R=5176/45, and rank−4R=176/45>0.

## Registry implications and limits

The coefficient-four witnesses refute #881, #1140 and #7778 in the preserved registry snapshot. These are three syntactic forms of one inequality. Along with #1128/#6055 and #6072, this checkpoint refutes **three distinct inequalities across six registry rows**, using two independently explored structural mechanisms. A registry disposition is not a claim of a new construction or a historically significant open-problem breakthrough.

The 2024 paper's Theorem 8 concerns a nearly-perfect **matching of size k** and gives R≥(3/2)k^(2/3)−√(k/2). Its constant-existence Conjecture 9 for arbitrary matching number follows from the subsequent FRACTIONAL-BOUND.md argument with c=2^(−1/3). That earlier proof gave c=1 only for bipartite graphs. The subsequent [complementary-weight proof](CONSTANT-ONE.md) proves c=1 for all graphs, even for fractional matching number. Our full-rank family has a perfect matching and the same exponent order. The construction itself does not improve that published matching-number theorem. See `research/literature-independent.md` for the exact prior-art boundaries and the unconfirmed priority of our deductions.

Run `python3 verify_extensions.py` for exact finite certificates using integer inverse products or an integer determinant plus rank upper bound, and separately modular Gaussian elimination. Edge lists, rational sums, and hashes are saved under `data/`.
