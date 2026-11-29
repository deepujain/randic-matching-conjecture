# Mathematical review brief

## Question and conventions

For a finite simple undirected graph, how small can the ordinary Randić index R or harmonic index H be at a prescribed maximum fractional matching mass F?

Each unordered edge is counted once: R = sum 1/sqrt(d_u d_v), H = sum 2/(d_u+d_v). Degrees are original graph degrees in each partition argument. The ordinary maximum matching size is ν; real adjacency rank is r. Fractional matching capacity at each vertex is one. Minimum maximal matching is a different parameter. Isolates are harmless and the empty case is separate.

## Claims to assess separately

| ID | Precise candidate statement | Where to inspect | Main risk |
| --- | --- | --- | --- |
| U | R ≥ F^(2/3), hence ν ≤ R^(3/2) and r ≤ 2R^(3/2), for every graph | Main text, “The uniform bound” | Licenses for constrained minimization; disconnected classical premise; positivity and boundary cases |
| R | R ≥ (3/2^(1/3))F^(2/3) − C F^(1/3)[log(2+F)]^P, with fixed absolute finite C,P > 0; sharp leading coefficient | Main asymptotic statement and Appendix A | Each original-degree payment; cumulative lost mass; constants and thresholds uniform before choosing graph-dependent round count |
| H | H ≥ sqrt(8F) − 185/6 universally | Main harmonic statement; Appendix B universal bound | Degree-prefix charges and fractional matching capacities; conservative constant |
| E | H > sqrt(8F) − 31/8 for F ≥ 7,777,636; rank consequence for r ≥ 15,555,272 | Main harmonic endpoint statement; Appendix B eventual finite bound | Greedy cutoff, strict inequalities, elimination of exceptional cases and exact scalar threshold |
| S | Asymptotic deficits sqrt(8F)−H and 2sqrt(r)−H have sharp uniform limiting upper constant 31/8 | Main matched-core/hub/private-leaf construction plus E | A single connected full-rank sequence must approach the claimed deficit, and E must bound all sufficiently large parameters |

Uniform constants attained at a single edge differ from the large-parameter leading coefficient. The drawing sizes illustrate edge patterns; the asymptotic size choices are in the captions and text.

## Completed model scrutiny and requested specialist work

Five model perspectives read the full baseline manuscript, with deep specialist checks divided across matching/extremal graphs, quantitative iteration, harmonic inequalities, source attribution, and mathematical exposition. Their cross-examination and final edits are recorded in the [review ledger](../research/FIVE-PERSPECTIVE-REVIEW.md). No sustained theorem defect was found in those bounded checks. This does not substitute for the external assessment requested here.

The revised paper defines the asymptotic assertion through tail suprema: D_F(M)=sup over F(G)≥M of sqrt(8F(G))−H(G), and D_r(M)=sup over r(G)≥M of 2sqrt(r(G))−H(G). Both limits as M tends to infinity equal 31/8. Each conclusion needs the uniform eventual bound and the unbounded full-rank witness sequence.

## Suggested review passes

### First: short theorem and formulation

- Reconstruct the split into z and 1−z rather than accepting the proof map as evidence.
- Check T≤m and S≤m sqrt(2m); verify the regime F<m≤2F² before substituting T=m.
- Check the small-F concavity argument and exact sum-of-squares identity.
- Verify the classical order bound under disconnected graphs and r≤2F. The generally false r≤2ν is not used.
- Compare U with Conjecture 9 and the following discussion in the exact cited 2024 version. Flag a stronger existing theorem if known.

### Second: strongest asymptotic result

- Follow the appendix dependency chain: paid cross-edge comparison, loaded-row payment, additive exception, finite exponent improvement, and fixed polylogarithmic correction.
- Check that used and unused weights are disjoint in the accounting and every denominator uses the stated degrees.
- Inspect unloaded rows, zero loads, clipped allowances, shifted thresholds, chronological mass bounds, and all-hub counting.
- Verify all inherited coefficient/threshold gates before allowing the finite round k(F). A proof for each fixed epsilon alone is insufficient for the stated fixed logarithmic power.
- Decide whether the lengthy refinement is correct and useful enough for the same paper, or should be deferred while publishing a shorter theorem.

### Third: harmonic endpoint

- Recompute the external kernel charge and the monotonicity in the defect variables.
- Check the b≥35 versus bounded-b split and the numerical threshold using exact inequalities.
- Verify F=(a+2b)/2, nonsingularity, H=4b−23/8+O(1/b), and sqrt(8F)=4b+1+O(1/b) for a=4b².
- Check whether existing harmonic-index/fractional-matching results imply or improve H, E or S. Start with the concrete unread harmonic theorem bodies named in [the source comparison](PRIOR-ART-COMPARISON.md).

## Boundaries

No bounded O(F^(1/3)) Randić error is proved here. The harmonic 31/8 inequality at every smaller finite mass is not proved here. Leading constructions and the rank bridge have prior art. The code checks finite witnesses; it does not prove the universal statements. No historical novelty or human referee approval is claimed.

## Requested response

Please assess each claim independently. A defect in the long refinement need not invalidate the short theorem.

| Field | Requested information |
| --- | --- |
| Claim and location | ID above; exact theorem/equation/paragraph and source revision |
| Finding | Error, missing justification, citation overlap, or presentation concern |
| Evidence | Counterexample, failed algebraic step, necessary hypothesis, or precise source theorem |
| Consequence | Which conclusions survive, weaken, or fail |
| Repair | Smallest sufficient correction, if known |
| Scope | Parts actually checked and dependencies treated as trusted |

A limited check is useful when clearly labeled. Acceptance, publication suitability and novelty should be evaluated separately from correctness.
