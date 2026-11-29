# Current claims and evidence

For finite simple undirected graphs, R is the ordinary unordered-edge Randić index, F the maximum fractional matching mass, ν the maximum matching size, H the harmonic index and r the real adjacency rank. Degrees are always those of the original graph in each proof. Isolates are harmless; edgeless cases are handled separately.

| Current conclusion | Scope and evidence | Limit |
| --- | --- | --- |
| R ≥ [3/2^(1/3)]F^(2/3) − C F^(1/3)[log(2+F)]^P | Fixed finite absolute C,P; complete proof in manuscript Theorem polylogR, with source and integration reviews linked from README | Leading coefficient sharp; constants huge and unoptimized. Bounded O(F^(1/3)) error not established here; log loss not proved necessary. |
| R ≥ F^(2/3), ν ≤ R^(3/2), r ≤ 2R^(3/2) | Every graph; complementary weights and stated classical inputs; [readable proof](CONSTANT-ONE.md) | Uniform constants one and two sharp at K₂; these differ from asymptotic multipliers. |
| Power 3/2 and asymptotic rank multiplier (2/3)^(3/2) are sharp | [Matched-join families](STRONGER-RESULT.md), current Randić theorem and known bridge r≤2F | Constructions and bridge have credited prior art; not a new graph operation. |
| F ≤ ceil(H)[ceil(H)+1]/2 and H ≥ √(8F) − 185/6 | Every graph; [degree-prefix and effective-weight proof](HARMONIC-BOUND.md), manuscript harmonic theorem | 185/6 conservative; best constant valid at every finite mass remains between 31/8 and 185/6. |
| H > √(8F) − 31/8 for F ≥ 7,777,636 | Full finite proof in manuscript sharpH; rank consequence H>2√r−31/8 for r≥15,555,272 | Same constant at every smaller mass not established here. |
| lim D_F(M) = lim D_r(M) = 31/8 as M→∞ | Eventual bound plus a connected full-rank family with r=2F approaching that deficit | Uniform asymptotic statement; not a finite all-mass theorem. |
| Cross-rectangle stability and one-third errors in specified core classes | [Scoped cross-edge statement](research/overnight-randic-rectangle-stability.md), [restricted cores](research/overnight-randic-incomplete-core.md) | Neither full-graph classification nor universal bounded one-third error. |
| Three distinct linear registry inequalities fail | Six syntactic rows in [preserved source snapshot](data/source-rows.json); integer/rational witnesses with separate modular elimination | Refutations of snapshot statements; not certification of their later historical disposition or novelty. |
| Suggested constant one after Conjecture 9 of inspected 2024 source follows | Universal R≥F^(2/3)≥ν^(2/3) | Mathematical implication relative to that version; historical priority unresolved. |

Here D_F(M) is the supremum of sqrt(8F)−H over finite simple graphs with F≥M, and D_r(M) is the supremum of 2sqrt(r)−H over graphs with r≥M. The eventual bounds provide the uniform upper direction; the connected full-rank sequence provides the lower direction on every tail.

The rank bridge uses fractional edge weights; it does not assert the false general statement r≤2ν (a triangle is a counterexample). The strongest current paper includes both 185/6 and the eventual 31/8 theorem. Earlier error 285, restricted leading-coefficient arguments and weaker Randić exponents are historical stages, preserved in the [archive](research/README.md).

The [full critical review](research/FULL-REVIEW.md) records sentence/paragraph coverage, comments, accepted changes and verification. Language-model audits are correlated checks. No external human referee acceptance, proof-assistant certification, historical novelty, submission readiness or award significance is established by those checks or by finite computation.

The [five-perspective review](research/FIVE-PERSPECTIVE-REVIEW.md) records a later full-paper reading from five specialist model perspectives, their distinct proof depths, adversarial exchanges and accepted exposition repairs. The [current revision manifest](data/five-review-verification.json) identifies the rewritten source and PDF. Historical audits and manifests describe earlier snapshots.
