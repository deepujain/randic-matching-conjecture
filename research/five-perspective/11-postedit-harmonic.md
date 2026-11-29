# Post-edit harmonic audit

Audited the actual revised `manuscript.tex` against the frozen baseline. Revised source SHA256 at inspection: `36f9e4f30d875ebb65f0c71cbef67e26b3c13c84e89e226c9832aacf78097d51`.  Scope: changed harmonic statements and equations, their neighboring dependencies, and the complete source diff. This is a bounded follow-up to the complete initial reading, not another complete manuscript proof audit. No source/repository edits were made.

**Verdict: the harmonic mathematical edits are correct and preserve the original theorem scope. One minor wording ambiguity should be fixed before final delivery.**

- **Tail suprema and limit inference (revised lines 318–340 and 412–418): correct.** Both suprema range over all finite simple graphs, with the correct threshold parameter. They are finite by the universal bounds, and nonempty at every finite threshold by the extremal sequence. For M beyond the corresponding theorem threshold, every individual deficit is strictly below 31/8, hence its supremum is at most 31/8. The family has both parameters unbounded and deficits tending to 31/8, hence each tail supremum is at least 31/8. In fact each tail supremum equals 31/8 for every sufficiently large M, although no graph need attain it. Thus both displayed limits follow. The text does not incorrectly assert a strict bound on the supremum. It preserves the explicit caveat about smaller finite masses and introduces no stronger finite-graph inequality.

- **External cross-charge equation (lines 1874–1894): correct.** The inserted degree-sum estimate follows from d_v=d_X(v)+d_Y(v), d_X(v)≤b, and Σ_{v∈Y}d_Y(v)=2m. Summing 2/d_u−2d_v/d_u² over cross neighbors yields exactly the inserted lower bound. The internal-X correction counts its endpoint terms twice and its harmonic contribution once, giving the stated K_0 without a missing factor.

- **Explicit reciprocal tangent bounds (lines 1943–1956): correct.** The first two inequalities are tangent estimates for reciprocal functions at 4/3 and 1. The gamma estimate follows from gamma≤324/(49b). Subtracting 1+A gives constant 1/12, coefficient −6409/(2352b), and quadratic correction −324/(49b²), exactly the displayed polynomial. No sign was reversed when subtracting the upper bound on gamma/3 or A.

- **Q_a, Q_E and sequential minimization (lines 1983–2009): correct formulas and order.** Holding actual P,E fixed makes m=P+E constant, giving precisely the inserted Q_a. After reducing a to zero, differentiating in E gives precisely Q_E, including the −b/P² term. The available derivative bounds license these two separate paths. No unsupported simultaneous minimization was introduced.

- **Unused v=w/b:** removed; no remaining dependency on v was found in the harmonic argument. Explicit local definitions of H_X,H_Y,P,E help prevent notation collisions.

## Minor wording correction

Immediately after displaying Q_a, revised lines 1990–1991 say “Its reciprocal denominator is positive and at most (143/105)b.” The displayed reciprocal has denominator `(b+1−a+E/P)^2`, whose numerical bound is quadratic in b. The intended bound is on the unsquared base. The following positive-derivative estimate uses that intended, correct bound, so this is an ambiguity introduced by attaching the old prose to the new derivative display, not a mathematical failure of the proof.

Replace those words with:

> The quantity s=b+1−a+E/P is positive and at most (143/105)b. Consequently P/s²>(105/143)²>1/2.

This preserves all estimates and removes the only follow-up editorial issue found.

No accidental strengthening of the universal bound, eventual threshold, strict finite inequality, rank implication, construction claim, or asymptotic conclusion was found. Historical priority and PDF rendering remain outside this audit.

## Final wording readback

Directly checked the current manuscript at SHA256 `f08a732098dd22d9ae0eed355aa4fa8a246d0df0a5317ffa74f2076b75663536`. The earlier audit and its snapshot hash above remain the provenance for the full post-edit mathematical review.

The current text now says “The quantity b+1−a+E/P is positive and at most (143/105)b.” This explicitly bounds the unsquared base and resolves the sole wording issue identified above. The two tail-supremum limits are now typeset in a display, with exactly the same mathematical conclusion and finite-mass caveat. Neither adjustment changes or strengthens the theorem.

Inspection limits: this final readback directly inspected those two current source regions, their neighboring derivative/theorem context, and the relevant current git-diff tail against the repository baseline. I did not retain the previous intermediate manuscript as a separate file and therefore did not execute a byte-for-byte diff against hash `36f9e4f30d875ebb65f0c71cbef67e26b3c13c84e89e226c9832aacf78097d51`. The statement that no other mathematical content changed since that audit is supplied by the integrator, not independently established by this narrow readback. No remaining harmonic wording or mathematical objection was found in the inspected final changes. Only this report was edited.
