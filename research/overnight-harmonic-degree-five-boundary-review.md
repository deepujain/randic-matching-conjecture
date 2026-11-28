# Independent audit of the degree-five harmonic boundary refinement

Written 2026-11-28. **Verdict: PASS at the exact artifact below.** The specialized penalties, degree-34 necessity, more-than-half degree-two boundary, fixed-support alternatives and disjoint harmonic payment reconstruct correctly. No mathematical correction is requested.

This is a symbolic audit, not formal verification, external human peer review or literature-priority assessment. It does not establish either global low-deficit deletion statement or a finite `31/8` theorem.

## Exact source and scope

Audited `overnight-harmonic-degree-five-boundary.md`, SHA-256:

`5cdf8b1eb60ec4a582490417b6412bf1b2bc80b73a521dd41ba977b32e3984ec`.

Read the complete source and compared its penalties and fixed-support use with the previously derived and independently reviewed source `overnight-harmonic-low-deficit-twins.md`, SHA-256 `9279a411f500002ce983c6a652f2a0cb0b524fd36a4bbb2d90c982c8b2aeb61c`. The current canonical Warp Speed guidance and quality contract were reread. The lead owns the existing research workflow; this is an isolated bounded review with one output path.

Only this review was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, source/core edit, compilation, publication, commit, contact or delegation was performed.

## 1. Specialized penalties and degree bound

Substituting k five into the accepted boundary factor gives exactly the four rational expressions in equation (2). They are positive and decrease as neighbor degree increases; the equivalent reciprocal-product form makes that ordering immediate. Since module neighbors have degree at least six, and twins have degree five, every penalty vertex lies outside both sets. The fixed matching allows at most one protected leaf neighbor, while unprotected leaves were explicitly excluded because they already supply a safe deletion.

For positive r, the worst one-leaf relaxation has numerator

    4(2d+5)(d+2)+6d(d-7)(d+3)
       =6d^3-16d^2-90d+40.

Subtracting from five times `d(d+1)(d+2)` yields `-d^3+31d^2+100d-40`. For `7<=d<=33`, its successive lower bounds `-2d^2+100d-40>=34d-40>0` are correct. At d six, r is zero and the penalty vanishes. Thus every witness with P_s greater than five has degree at least 34. If all five module neighbors have degree at most 33, every summand in the sufficient deletion lower bound is strictly positive, giving the stated strict same-F deletion.

## 2. Degree-two dominance

The relaxed estimate (5) is valid even when its parameters are not literal neighbor counts: it increases r and the possible leaf count in a formula with nonnegative coefficients. No negative category count is needed.

Direct common-denominator subtraction gives

    xi_2-xi_3=2(d+5)(d+4)/[(d+1)(d+2)(d+3)],
    (xi_1-xi_3)/(xi_2-xi_3)=2+3/d.

Solving the strict upper-bound failure condition yields exactly the source's Q(d). Its difference from d/2 has numerator `23d^3+87d^2-20d-120` over the displayed positive denominator. Both grouped parts are positive for d at least six, so Q(d) is strictly larger than d/2.

Consequently P_s greater than five requires more than half of s's neighbors to have degree two. Conversely, if every s has at most half degree-two neighbors, its relaxed upper bound is strictly below five, proving safe strict twin deletion. Neither converse to the witness condition nor implication from a global deficit is asserted.

## 3. Fixed matching and unprotected boundary

The complement U of the protected support is independent: an edge between two zero-load vertices would allow an additional positive matching coefficient. Thus S lies in W, and both neighbors of each unprotected degree-two boundary vertex lie in W.

Every vertex of A_s is saturated by the fixed matching. The total directed weight from A_s into S is at most the sum of the five unit capacities in S, so the escaping directed weight is at least `|A_s|-5`, with zero also a lower bound. Fractional weights and edges between protected boundary vertices are fully allowed; the argument assumes no integral partner choice.

If three unprotected degree-two boundary vertices have the same other neighbor, they form a degree-two false-twin module outside the same support. In the already assumed absence of any unprotected leaf, the accepted degree-two result deletes one of that module strictly. Therefore under the stronger promise of no safe outside deletion anywhere, every other neighbor appears at most twice. The resulting count of distinct protected partners is at least the stated ceiling.

Combining `|A_s|+|Z_s|=n_2>d_s/2` gives one class larger than `d_s/4`. Its respective escape-mass or distinct-partner consequence follows with the correct strict inequality. No support swap or optimum replacement has been assumed.

## 4. Directed multiplicity and disjoint harmonic payment

The edges from s to its degree-two neighbors contribute exactly `2n_2/(d_s+2)`. Every escape edge avoids S, because its first endpoint is a degree-two vertex outside S and its second endpoint is required outside S. These two displayed edge sets are therefore disjoint.

For positive M_s, weighted reciprocal Cauchy on the directed escape incidences gives

    sum_directed 2z_vy/(2+d_y)>=2M_s^2/(2M_s+D_s).

Each corresponding unordered edge has actual harmonic weight `2/(2+d_y)`. A directed incidence has weight at most that original edge weight, since z_e is at most one. An edge with both endpoints in A_s appears twice; no edge appears more than twice. Thus the entire directed sum is at most twice the actual escape-edge harmonic contribution, which proves exactly `H(E_s^esc)>=M_s^2/(2M_s+D_s)`. The factor two has been included in the correct direction.

Adding this to the disjoint s-boundary contribution proves equation (9). If M_s is zero, nonnegativity permits the specified zero convention. The original degree moment D_s remains present; no matching-capacity assertion bounds the degrees of escape partners. At a witness, the first term strictly exceeds `d_s/(d_s+2)` as claimed.

## Disposition and limits

PASS. The note makes the local obstruction more restrictive and records a valid paid portion of H using disjoint original edge sets. It correctly stops before adding that portion to a global bound already using the same edges. A residual matching/degree-change certificate or a different global inequality is still required to connect either low-deficit promise to safe deletion. No low-deficit counterexample, global theorem, novelty or threshold improvement is certified. Source rehash and whitespace validation accompany handoff.
