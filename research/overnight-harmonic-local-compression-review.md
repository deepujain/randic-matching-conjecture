# Independent audit of the protected false-twin compression obstruction

Written 2026-11-28. **Verdict: PASS at the exact source below.** The exact matching masses, harmonic derivative, classification of all induced same-mass reductions, protected-support/cover robustness, rational witness and linear support-size obstruction are correct. No mathematical correction is requested.

This is a symbolic audit, not formal verification, external human peer review or a literature-priority assessment. The result obstructs an unconditional induced compression rule. It does not obstruct a reduction with a proved low-deficit hypothesis, alter the eventual finite threshold, or disprove the finite `31/8` inequality.

## Artifact and boundary

Audited `overnight-harmonic-local-compression.md`, SHA-256:

`958a078497c950f2553ec6fe4c0d19d803e9b06507e9fb5ffd4e514c83b071ff`.

The complete source was read. Its graph calculations are self-contained. For its final compatibility assertion I directly checked the candidate-set degree hypothesis in `overnight-harmonic-bounded-mass.md`, SHA-256 `71582bf893b1d6c5909f8ecb0c8855531bd6fb8954b825af0241bc7b5281d944`. No nonregular-core envelope or cover-frontier claim is required as a mathematical premise.

Only this review was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, source/core edit, compilation, publication, commit, contact or delegation was performed.

## 1. Matching and cover certificates for all t

The graph degrees are exactly `r+t`, two, one and five for hubs, arm middles, arm ends and twins, respectively. For `t<5`, all `5r` arm-pair edges plus `t` distinct hub-twin edges form a matching of size `5r+t`. The integral cover consisting of all arm middles and all twins has the same objective, so the fractional optimum has that value.

For `t>=5`, use all arm pairs and five distinct hub-twin edges. Its mass is `5r+5`, matched by the cover assigning one to hubs, one-half to every arm vertex and zero to twins. Hence `F=5r+min(5,t)` exactly in every case, including `t=0` and `t=5`. The support of the displayed optimum for `t>=5` has `10r+10=2F` vertices. The remaining twins have the claimed common neighborhood and degree.

## 2. Exact harmonic change and interval monotonicity

Arm-pair weights are `2/3`, hub-arm weights are `2/(r+t+2)`, and hub-twin weights are `2/(r+t+5)`. Their multiplicities `5r`, `5r` and `5t` give equation (3) exactly with recomputed degrees in each graph.

Differentiation yields the stated reciprocal-square difference. Clearing its positive denominator gives

    (r+5)(r+t+2)^2-r(r+t+5)^2
       =-r^2+(4t-1)r+5(t+2)^2.

For `0<=t<=K` and `r>=8(K+3)`, the middle term is at most `r^2/2`, and the last term is strictly less than `5r^2/64`. Therefore the numerator is strictly below `-27r^2/64`. The monotonicity is strict throughout the real interval, proving every asserted integer comparison. In particular it includes degree-induced increases on all surviving hub-arm edges, rather than counting only removed twin edges.

## 3. All induced same-F reductions

Deleting one hub admits the cover of size `5r+4` consisting of remaining hubs and all arm middles. Deleting one arm middle admits all hubs and remaining arm middles, again of size `5r+4`. Deleting an arm end admits all hubs and every arm middle except its partner; that partner's only surviving edge is covered by its hub. Each construction is valid for the relevant one-vertex-deleted graph.

Any further induced deletion cannot increase fractional matching mass. Thus deleting even one hub or arm vertex precludes preserving the original `F=5r+5`. A same-F induced subgraph must retain all these vertices and can only reduce the twins. By the exact mass formula it must retain at least five twins. These are all possible induced same-F subgraphs, up to twin permutation.

For a proper one, the twin count decreases from `K` to some `j` with `5<=j<K`; the derivative comparison gives strictly larger harmonic index. This includes deleting any subset outside a selected protected support and rules out every induced reduction of that type, rather than only a single preselected vertex. Identifying false twins while retaining their common neighborhood has the same simple-graph result as twin deletion, so the specifically stated merge operation is covered too.

## 4. Robustness to protected support and cover choices

Pair any optimum with the fixed half-valued-arm cover. Every arm-end vertex has positive cover value and must be saturated. Its sole arm-pair edge consequently has weight one, filling its partner arm middle as well. All hub-arm weights vanish, and all hubs must be saturated by twins. The remaining bipartite matching face admits integral extreme optima, choosing five distinct twins. Twin symmetry removes any dependence on that choice; the induced-subgraph classification is stronger and applies without selecting a protected optimum at all.

For `K>=6`, each individual twin can be omitted from some optimal matching, using five other twins. Complementarity with that matching forces this twin to have value zero in every optimal cover. Repeating for each twin forces all hub cover values to be at least one. Each arm pair independently requires total value at least one, and the optimum is `5r+5`; hence all hub values must be exactly one. Thus choosing another optimum cover cannot hide the five hubs or avoid the module obstruction. No claim that every arm vertex is forced to one-half in every optimum cover is needed.

## 5. Compact rational witness and asymptotic size consequence

At `r=33,K=6`, the derivative numerator increases with `t>=0` because its derivative is `4r+10(t+2)>0`. Its endpoint value is `-1089+759+320=-10`, so the required strict monotonicity still holds despite this example using a smaller r than the general sufficient bound.

Here `F=170`, support order `q=340`, and total order 341. The classification leaves only the deletion of one twin. Direct subtraction gives

    H_33(5)-H_33(6)=33/164-95/473
       =(15609-15580)/77572=29/77572>0.

No decimal calculation is required.

For `r=8(K+3)`, exact counting gives `q=80K+250`, total order `81K+245`, and excess `K-5~q/80`. Since no proper induced same-F harmonic-nonincreasing reduction exists at all, this sequence excludes an unconditional theorem always producing such an induced reduction to `q+o(q)` vertices. The quantifier is appropriately limited to induced reductions preserving the exact optimum and not increasing H. It does not exclude larger linear bounds, other graph operations, or paid transformations.

## 6. Far-from-sharp and prior-compression scope

Along that sequence, `H>=10r/3` grows linearly while `sqrt(8F)` grows as the square root of r. These are not candidate finite-conjecture counterexamples or near-extremal graphs.

For an outside candidate set of at most `K-5` twins, each active hub has at least `r+5` noncandidate neighbors and total degree `r+K`. With `r>=8(K+3)`, its degree is nowhere near the prior averaging lemma's required `16(k_u+1)(c+1)` when `c=5`. That lemma's sufficient deletion hypothesis is absent. The note therefore does not contradict the existing finite but enormous protected-support compression bound.

## Disposition

PASS. The source supplies an exact unconditional false-twin compression obstruction, robust to optimal support and cover choices, while separating it from the universal finite harmonic target and low-deficit reductions. No threshold improvement, novelty or conjecture counterexample is certified. Source rehash and whitespace validation accompany handoff.
