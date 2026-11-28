# Independent exploration: uneven dense cores defeat every constant

The coefficient-4 inequality is false, and the ratio rank(A)/R is unbounded. I independently derived this using complete bipartite cores with private leaves. The lead subsequently supplied a stronger full-rank, both-parts-matched construction, whose rank and Randić formulas I independently checked symbolically below. A known generalized-windmill construction supplied by the literature role also gives small exact counterexamples. No novelty claim is made for any family or formula here.

Scope: read `research/round-2.md` and `PROOF.md` at the supplied baseline `b9bd585`; edited only this report and `research/exploration-check.py`. No shared-core edits, Git operations, publishing, external contact, schedules, or old-pilot work. The mathematical computations use integers and rational arithmetic; the elapsed-time measurement alone uses a floating-point clock.

## 1. Independent family: a complete bipartite core with private leaves

Let H=K_{a,b}, a,b≥1, and attach one private leaf to every core vertex. Set k=a+b. This graph is connected, simple, **bipartite**, and has 2k vertices. For any core adjacency matrix B,

    A = [ B I ],    A^(-1) = [ 0  I ].
        [ I 0 ]               [ I −B ]

Both products are the identity over the integers. Consequently rank(A)=2(a+b), and the private leaves form a perfect matching. The core vertices on the two sides have degrees b+1 and a+1, respectively. Counting each edge once gives

    R = ab / sqrt((a+1)(b+1)) + a / sqrt(b+1) + b / sqrt(a+1).

For a fixed a=m²−1, as b tends to infinity,

    R/b → 1/m,       rank(A)/b → 2,
    rank(A)/R → 2m.

Since m can be arbitrarily large, no finite universal coefficient c in rank(A)≤cR exists, **even for connected bipartite graphs with nonsingular adjacency matrices and an explicit perfect matching**.

There is also a single rational parameter family: for integer s≥2, set a=s²−1 and b=s⁴−1. Then

    rank(A) = 2(s⁴+s²−2),
    R = 2s³−s+1−2/s−1/s²+1/s³ < 2s³.

As rank(A)>2s⁴, the ratio is greater than s. This proves unboundedness without exchanging a two-parameter limit.

One convenient exact coefficient-4 witness is a=8,b=224: 464 vertices, 2,024 edges, rank 464, and

    R=5176/45,       rank(A)−4R=176/45>0.

The checker explicitly constructs its adjacency and integer inverse, verifies both products entrywise using sparse integer multiplication, and checks the degree sequence and exact edge-class Randić formula.

Mechanism: in K_k with private leaves all core degrees are equal, giving a core contribution near k/2. An uneven bipartite core has many fewer degree-normalized core edges relative to its number of vertices. Raising the smaller core side also suppresses the abundant private-leaf contributions. The private leaves preserve full rank independently of that degree imbalance.

## 2. Known windmill family: small exact witnesses

The literature role supplied Akbari et al., arXiv:2402.12884, §5 Proposition 7 as relevant prior art. I have not independently audited the external paper's precise wording here; the literature role owns that source assessment. The following formulas and witnesses are independently derived from the graph definition, not inferred from a numerical eigenvalue computation.

Take K_{a,b}, with a even, and add a perfect matching inside the a-class. Its adjacency matrix is

    A = [ M  J ],       M²=I,
        [ Jᵀ 0 ]

where M is the matching permutation matrix. Integer row/column operations give diag(M,−aJ_b). Therefore rank(A)=a+1. The degree classes are b+1 on a vertices and a on b vertices, giving

    R = a/[2(b+1)] + ab/sqrt(a(b+1)).

Two witnesses:

| a,b | Vertices | Rank | R | Exact proof rank>4R |
| --- | ---: | ---: | --- | --- |
| 140,3 | 143 | 141 | 35/2+3sqrt(35) | 71²−12²·35=1>0 |
| 144,3 | 147 | 145 | 36 | 145−4·36=1 |

The square comparison is legitimate because both sides of 71>12sqrt(35) are positive. The 143-vertex graph has 490 edges and nullity two. These are explicit counterexamples to a universal coefficient 4, not merely limiting obstructions.

The exact bounded enumeration checked all 62,250 parameter pairs with a even, b≥1 and a+b≤500. It found no smaller witness in this **defined windmill family** than (140,3), and no smaller rational-R witness in that family than (144,3). This is not a minimum-order claim among graphs generally. The checker independently verifies ranks over F_101 and by integer block elimination for (140,3), (144,3), and (216,5).

For even integer s, a=s³,b=s−1 gives rational values

    rank(A)=s³+1,       R=3s²/2−s.

Thus rank/R grows like 2s/3. This known-family mechanism is stronger in order growth than the private-leaf example, but these graphs have nullity b−1 rather than full rank.

## 3. Lead-supplied strengthening: match both even parts

This part was suggested by the lead after the sole computation below had finished. I independently checked it symbolically; **it was not executed in the checker by me**. The lead should run an exact implementation before integrating a computational certificate.

Let a,b≥2 both be even. Add a perfect matching within each part of K_{a,b}. Write

    A = [ P  J ],       P²=I_a, Q²=I_b.
        [ Jᵀ Q ]

Eliminating P gives Schur complement S=Q−aJ_b. Since Q1=1, S has eigenvalue 1−ab on the all-ones vector. On its orthogonal complement S=Q and has only eigenvalues ±1. Equivalently, the determinant lemma gives

    det(A)=det(P)det(Q)(1−ab) ≠ 0.

An explicit rational inverse certificate for S is

    S^(-1) = Q + [a/(1−ab)]J_b,

as direct multiplication verifies using QJ=JQ=J and J²=bJ. Thus A is nonsingular and rank(A)=a+b. Every vertex has a matched partner. Counting the two internal matchings and the cross edges gives

    R = a/[2(b+1)] + b/[2(a+1)] + ab/sqrt((a+1)(b+1)).

For odd integer t≥3, choose a=t³−1 and b=t−1. These are even, n=t³+t−2, and

    R = 3t²/2−t−3/(2t)+3/(2t²)−1/(2t³) < 3t²/2.

Since n>t³, rank/R>2t/3. In particular no constant coefficient works even with full rank and an explicit perfect matching. More strongly, for every fixed p<3/2,

    rank(A)/R^p → infinity.

Therefore no bound rank(A)≤C R^p can hold universally with a fixed C and p<3/2, even restricted to these nonsingular graphs. This is an obstruction, not a proof that exponent 3/2 suffices.

Two convenient exact, algebraically checked witnesses in this family are:

- **Rational:** a=168,b=8. It has n=rank=176, 1,432 edges and det(A)=−1343. Its degree classes are 9 and 169, so R=28/3+4/169+448/13=22216/507 and rank−4R=368/507>0.
- **Smaller radical:** a=128,b=4. It has n=rank=132 and det(A)=−511. Here R=64/5+2/129+512/sqrt(645). Subtracting the rational terms from rank−4R leaves the positive comparison 52076/645 > 2048/sqrt(645). Squaring reduces it to 52076²=2,711,909,776 > 2,705,326,080=2048²·645. No minimum-order claim is made.

## Computation record and limitations

Exactly one local exploratory computation process was used:

    python3 research/exploration-check.py

Working directory: `the repository root`. Seed: none; no randomness. Process wall ceiling: 180 seconds. The successful script reported elapsed time **0.032018625002820045 seconds**, with all assertions passing. It checked the windmill finite parameter enumeration, three integer block reductions, three modular ranks, the radical square gap, rational R values, rational-family substitutions and both sparse integer inverse products for the private-leaf witness. Its successful stdout is retained in the task tool transcript. It creates no extra output artifact.

The sole computation preceded Section 3, so the both-parts-matched examples there are exact symbolic findings awaiting the lead's independent executable check. The 180-second budget was not used to launch additional processes or repeat the checker. No numerical eigenvalue candidate is presented as a theorem. Construction novelty and exact registry disposition remain separate literature questions; the known windmill reference in particular precludes promoting that mechanism as a new discovery merely because we derived its formulas independently.

## 4. Independent adversarial audit of the proposed universal upper bound

The lead later requested a separate skeptical check of a proposed upper bound. **Verdict: the algebra is valid.** No numerical screen or additional computation process was used. This is a mathematical verdict; the exact wording and prior-art status of Conjecture 9 in arXiv:2402.12884 remain for the source/literature audit.

For every finite simple undirected graph, with ordinary real adjacency rank r, matching number ν, and edge-once Randić index R,

    ν ≤ 4R^(3/2),       r ≤ 8R^(3/2).

Equivalently,

    R ≥ 4^(−2/3) ν^(2/3),       R ≥ r^(2/3)/4.

**Complete derivation and checks.** If m=0, then R=ν=r=0 and there is nothing to divide by. Otherwise write ρ for the largest adjacency eigenvalue, d_v for degrees, and S=sum_{uv in E}sqrt(d_u d_v). For the real vector x_v=sqrt(d_v), its squared norm is 2m and xᵀAx=2S. The symmetric Rayleigh bound therefore gives S≤mρ, with no factor of two missing. Cauchy–Schwarz on the m edge terms, using factors (d_ud_v)^(−1/4) and (d_ud_v)^(1/4), gives

    m² ≤ R S ≤ Rmρ.

Hence m≤Rρ. Since trace(A²)=2m is the sum of all squared real eigenvalues, ρ²≤2m. Squaring the preceding nonnegative inequality and dividing by m gives m≤2R². This uses neither regularity nor bipartiteness.

For any real D>0 let H={v:d_v>D}, L=V\H, h=|H| and e_LL=|E(G[L])|. The degree sum gives h≤2m/D≤4R²/D. Every edge of G[L] has both **original** endpoint degrees at most D, and therefore contributes at least 1/D to the original R. Thus e_LL≤DR; no replacement of original degrees by induced degrees is being made.

A matching has at most h edges touching H, because these disjoint edges can be assigned distinct endpoints in H. Its remaining edges lie in G[L] and number at most e_LL. Consequently ν≤h+e_LL.

For rank, order H before L and embed A_LL with zero rows and columns on H. The difference from A has rank at most 2h: its top h rows span at most h dimensions, and the remaining rows are supported in the h columns of H. Rank subadditivity and the rank-two adjacency contribution of each LL edge give

    r ≤ 2h + rank(A_LL) ≤ 2h+2e_LL.

This step does not use the generally false assertion r≤2ν (a triangle would refute that shortcut).

Take D=2sqrt(R), which is positive when m>0. Then h≤2R^(3/2), e_LL≤2R^(3/2), yielding the claimed constants. D need not be an integer. Isolated vertices do not enter any edge denominator and do not affect the argument. Strict membership d_v>D only strengthens the displayed weak inequality for h.

The bound's exponent 3/2 matches the obstruction in Section 3 up to constants. Therefore those symbolic constructions together with this proof identify the optimal universal power in inequalities of the form r≤C R^p, while making no optimal-constant claim. The matching bound similarly matches the Section 3 perfect matchings of size n/2 in exponent. Whether this settles a published conjecture must be stated only after checking its exact quantifiers and definitions.

One further standard construction transfers the exponent obstruction to bipartite nonsingular graphs: the bipartite double cover of a Section 3 graph has adjacency [[0,A],[A,0]], rank twice that of A, and R twice that of A because degrees are duplicated and every edge has two lifts. It is connected since the base is connected and has a triangle, and it has an explicit perfect matching. Thus its rank/R^p also diverges for p<3/2. This last observation is a symbolic corollary, not another executed experiment or novelty claim.

## 5. Fresh adversarial audit: improved constants through a fractional matching

The lead subsequently proposed a sharper argument. **Independent verdict: both improvements are valid.** They supersede the constants in Section 4:

    ν² ≤ Rm,          r² ≤ 4Rm,
    ν ≤ sqrt(2) R^(3/2),       r ≤ 2sqrt(2) R^(3/2).

Equivalently, R≥2^(−1/3)ν^(2/3) and R≥r^(2/3)/2. Again m=0 is handled separately. No additional computation was needed or run.

**Matching bound.** Let M be a maximum matching. Cauchy–Schwarz gives

    ν² ≤ (sum_{uv in M}1/sqrt(d_ud_v))
          (sum_{uv in M}sqrt(d_ud_v)).

The first factor is at most R. By the arithmetic–geometric mean inequality, the second is at most (1/2)sum_{v matched}d_v≤m. Matched vertices occur once in this degree sum; this is the essential feature that makes the direct argument stronger than the threshold estimate.

**Principal-minor step for rank.** A real symmetric matrix of rank r has a nonsingular principal submatrix of order r. One self-contained justification is that the coefficient of x^(n−r) in det(xI−A) is, up to sign, the nonzero product of the r nonzero real eigenvalues. The same coefficient is, up to sign, the sum of all order-r principal minors. Thus at least one such minor is nonzero. This relies on symmetry; it is not being assumed for an arbitrary nonsymmetric matrix.

Let U be the r indices of that principal submatrix. Since its determinant is nonzero, at least one permutation term has nonzero product. Let π be such a permutation of U. The adjacency diagonal is zero, so π has no fixed points. Define, for each unordered graph edge uv,

    z_uv = (1/2)(1_{u in U, π(u)=v} + 1_{v in U, π(v)=u}).

An indicator involving an endpoint outside U is zero. These weights satisfy 0≤z_uv≤1. Every vertex in U has weighted incident sum exactly one: it has one incoming and one outgoing permutation use, each contributing 1/2. Vertices outside U have weighted incident sum zero. A transposition uses its undirected edge twice and therefore gives weight one; a cycle of length at least three gives weight 1/2 to each cycle edge. In particular odd cycles cause no integrality problem. Summing incident weights yields sum_e z_e=r/2.

Weighted Cauchy–Schwarz now gives

    (r/2)² ≤ (sum_e z_e/sqrt(d_ud_v))
              (sum_e z_e sqrt(d_ud_v)).

The first factor is at most R because each z_e is between zero and one. For the second,

    sum_e z_e sqrt(d_ud_v)
      ≤ (1/2)sum_e z_e(d_u+d_v)
      = (1/2)sum_v d_v sum_{e incident v}z_e
      = (1/2)sum_{v in U}d_v
      ≤ m.

All degrees here are original graph degrees. This proves r²≤4Rm. Combining with the independently audited m≤2R² from Section 4 yields the stated constants.

This can also be viewed as the elementary support fact r≤2ν_f, where ν_f is maximum fractional matching size, together with ν_f²≤Rm. The explicit determinant-term construction above proves the needed support fact without invoking an optimization theorem. It carefully avoids r≤2ν, which would fail on odd cycles. There is no need to choose signs of determinant terms, exclude cancellation among other terms, or require the principal subgraph to be connected.

These are correctness conclusions, not novelty conclusions. Any assertion that this resolves a particular published Conjecture 9 still requires the literature role to confirm that conjecture's exact graph class, Randić convention and quantifiers.
