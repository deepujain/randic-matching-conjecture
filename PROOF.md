# A clique with private leaves refutes two rank–Randić inequalities

Historical first checkpoint: self-contained mathematical argument with two exact computational checks. Independent agent review subsequently passed; novelty remains unconfirmed. STRONGER-RESULT.md and UPPER-BOUND.md supersede the initial coefficient-four boundary.

## Source and exact statements

The registry accompanying Tristan Cazenave, *Lemmas and Conjectures in Spectral Graph Theory*, [arXiv:2611.03879v1](https://arxiv.org/abs/2611.03879v1), contains these entries marked `ouverte` in the downloaded source:

- #1128: rank(A) ≤ R(1+2), equivalently rank(A) ≤ 3R.
- #6055: rank(A) ≤ R+2R. This is the same inequality, not a second discovery.
- #6072: rank(A) ≤ (2+√2)R.

The setting is a finite, simple, undirected, connected graph with at least two vertices. A is its ordinary adjacency matrix, rank is over the reals, and R = Σ_{uv∈E} 1/√(d_u d_v), counting each unordered edge once. No regularity or bipartiteness restriction appears in these rows or in the paper's setting.

The source rows, original prefix formulas, and CSV digest are preserved in `data/`. The archive is a source snapshot, not a live assertion that no later resolution exists.

## Construction and rank

Let G_k be K_k with one new private leaf attached to each core vertex. This is the classical corona K_k ∘ K_1. For k≥2 it is connected and simple, with 2k vertices and k(k+1)/2 edges. Each core vertex has degree k; each leaf has degree one.

Ordering the core vertices first, its adjacency matrix is

    A = [ B  I ]       C = [ 0   I ]
        [ I  0 ],         [ I  -B ],

where B is the adjacency matrix of K_k. Direct block multiplication gives AC=CA=I. Therefore A has rank 2k. Equivalently, the leaf equations in Ax=0 first force all core coordinates to vanish, and then the core equations force the leaf coordinates to vanish.

## Exact Randić index and counterexamples

There are k(k−1)/2 core edges, each contributing 1/k, and k pendant edges, each contributing 1/√k. Thus

    R(G_k) = (k−1)/2 + √k.

For k=36, rank(A)=72 and R=35/2+6=47/2. Consequently

    rank(A) − 3R = 72 − 141/2 = 3/2 > 0.

This refutes #1128 and its equivalent #6055 with a 72-vertex, 666-edge graph. It is a convenient rational witness, not a claim of minimum order. Within the entire integer-parameter family, rank(A)>3R iff k−6√k+3>0; for k≥2 this holds exactly when k≥30. The family threshold does not establish global minimality.

For k=144, rank(A)=288 and R=143/2+12=167/2. To refute #6072 it suffices to show

    (288 − 2R)/R = 242/167 > √2.

Both sides are positive, and 242²=58,564 > 55,778=2·167². Hence the same family also refutes the larger coefficient 2+√2, using a 288-vertex graph. This is a distinct inequality; duplicate syntactic forms should not inflate the result count.

## General obstruction

For this family,

    rank(A)/R = 4k/(k−1+2√k) → 4.

Therefore no universal inequality rank(A)≤cR can hold with a fixed real c<4. This proves only the necessary lower bound on any such constant. It does not prove that coefficient 4 works for every graph. In particular, the registry's coefficient-4 entries #881, #1140, and #7778 are not refuted by this argument.

## Checks and limitations

Run `python3 verify.py` from this directory. The checker constructs explicit labeled graphs and verifies simplicity, connectivity, degrees, and the Randić sum from every edge. One rank certificate is an integer inverse checked by matrix multiplication. A second algorithm rebuilds each matrix from its edge list and proves full rank over F_101 by Gaussian elimination, which implies full real rank. The irrational comparison is reduced to an integer square comparison.

These are two algorithmic checks written in one session, not two independent researchers. No Lean theorem or external referee approval is claimed. Independent agent review was added in round 2; see research/review-independent.md. The construction and block-matrix facts are classical; novelty, if any, concerns the disposition of the exact registry entries. A literature search that finds no match does not certify novelty.
