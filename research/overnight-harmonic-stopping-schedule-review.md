# Independent audit of the changed harmonic stopping schedule

Reviewed 2026-11-28. Verdict: **PASS for the stated eventual finite theorem**.

Exact reviewed source: `overnight-harmonic-stopping-schedule.md`, SHA-256
`f5e8ead43989956d4cd0c16b0b222e556933b27eb4a30221c679ce97cec168c4`.

The source proves that every finite simple graph with maximum fractional matching mass `F>=7,777,636` has `H>sqrt(8F)-31/8`. The universal finite statement below that threshold, optimality of the schedule, and historical novelty remain unresolved. This review performs symbolic verification only: numerical/search diagnostic usage **0 seconds**, literature queries **0**. No source or core file was edited.

## Audit plan and scope

- Check the new forced phase and original-degree floor independently.
- Check every coefficient changed by the stopping schedule.
- Retain the full putative-violation constant through both normalized estimates.
- Verify both scalar variation paths, the final scalar inequality, and strictness at the mass threshold.
- Bind the verdict to the exact source hash and report the remaining scope boundary.

All five checks pass. This is a bounded independent mathematical review; the parent owns integration and publication. The graph-conjecture-lab Warp Speed adapter is absent, so no project adapter validation is claimed. Runtime experiments are inapplicable to this symbolic theorem audit.

## New stopping rule and degree floor

Forcing seven selections ensures the stopping threshold is nonnegative once the rule can apply and guarantees termination, even when every vertex must be selected. For terminal `b>=8`, the preceding count `b-1` was past the forced phase and failed the stopping test. Its selected maximum degree is therefore at least

    (b-1)^2-6(b-1)+1=b^2-8b+8=L.

Successive current maximum degrees cannot increase under deletion, and original degrees dominate degrees at selection. Thus this lower bound holds for all selected original degrees. The comparison `9L-7b^2=2b^2-72b+72>0` holds at 35 and increases thereafter.

The changed core denominator is correctly `b+Delta<=b^2-5b`. The finite used/unused and external-charge estimates are applied with this denominator and the new `L`; no old stopping-rule degree floor is retained.

## Surplus coefficient and the retained mass interval

The exact reciprocal difference is `(7b+1)/[b(b-5)(b+1)^2]`. The source's rational comparison `420175>419904` proves its excess over `4b/L^2` is positive for every `b>=35`. The bounds `1-2/b<=b alpha<=1`, `alpha>0`, and `K<9/2` follow with the stated signs.

The hypothesis needed for contradiction is correctly `sqrt(8F)-H>=31/8`. In particular the argument does not claim its stronger intermediate estimates for every nonnegative deficit. It gives the displayed quadratic `g_b` with coefficient `13/(8b)`. The derivative tests and both endpoint estimates are valid: `g_b(2)>0` and `g_b(sqrt(1+1/b))>0`. The lower endpoint numerator is `4b^2-97b-48`, positive at 35 and increasing. Consequently `1<P/b^2<4`, establishing positive retained mass before normalization.

## The surplus restriction and monotone defect removal

The normalization of the unused term is `e/(1-5/b)`, where `e=E/(Pb)`. Keeping `31/8` in the upper bound gives `A<=13/(8b)+324/(49b^2)` and `gamma<1/5`. A potentially negative numerator in `A` does not reverse this positive upper bound.

The function `phi` is strictly increasing on `e>=1/3`. Its margin at `1/3` is bounded below by

    [196b^2-6409b-15552]/(2352b^2).

The numerator is 233 at 35 and has positive derivative thereafter. Hence `e<1/3`, including exclusion of equality, and the stated bound on `m=P+E` follows.

The denominator of the positive `a` derivative term stays positive over the full scalar interval `0<=a<=b`. Its upper bound `(143/105)b`, together with `P>b^2`, gives a contribution greater than `1/2`. The three losses are bounded respectively by `6/b`, `10/b`, and `1/b`; the resulting lower bound `1/2-17/b` is positive at 35. Thus reducing `a` to zero decreases `Q`.

At `a=0`, the derivative in `E` is positive for every intermediate `E>=0`: the negative reciprocal term is bounded using its value at zero, and `b/P^2<1/b^3`. The reciprocal difference is greater than `5/b^3`. Thus reducing `E` to zero also decreases `Q`, giving the asserted expression `P/(b+1)+2b-b(7b+4)/(4P)`. The variation does not require intermediate scalars to be realized by graphs.

## Final scalar inequality and bounded counts

The decomposition of the scalar gap into `G+7/8+1/(b+1)-b(7b+4)/(4P)` is exact. If the last term is at most `7/8`, positivity is immediate. Otherwise its excess numerator is `7 delta-13b-14>0`, with `delta=2b^2+3b+2-P`; in particular `delta` is nonzero in this branch.

Rationalizing `G` gives the stated denominator. For `P<=4b^2`, `b>=35`, the root bounds `(41/20)b` and `(3/2)b` hold. The combined denominator is strictly less than `13b^3`, since `181476/14000<13`. It follows that `G>delta^2/(13b^3)` in the branch requiring this estimate. Using the positive excess numerator and `P>=b^2` gives the claimed lower bound, whose exact completion is

    k^2/13-7k/8+101/40=(k-91/16)^2/13+47/1280>0.

Since `F<=P+b`, the direction of the last square-root comparison is correct and excludes equality in the theorem as well as strict failure.

For terminal `7<=b<=34`, every remaining original degree is at most `b^2-5b<=986`. Restricting an optimal fractional matching leaves mass at least `F-34`, and every internal harmonic summand is at least `1/986`, so `H>=(F-34)/986`. At `F>=8(986)^2+68=7,777,636`, both quantities being squared are positive and

    (F-34)^2-8(986)^2 F
      =F[F-(8(986)^2+68)]+34^2>0.

The positive `34^2` term makes the final inequality strict even at the threshold. Graphs with fewer than seven vertices have `F<=3`, so they introduce no omitted case.

## Delivery receipt

Correctness, scope, evidence, policy, privacy, and truthful reporting pass for this local exact-source review. Collision avoidance passes because only the assigned review file is written. Local review delivery is complete; no commit, publication, CI result, or universal finite theorem is claimed. Recovery and runtime validation are not exercised. The reusable mathematical lesson is to retain the actual failure constant when tightening a finite surplus estimate; its use here is justified by the explicit contradiction hypothesis.

No mathematical correction is required before parent consideration of the reviewed theorem. Any change to the source requires renewed exact-artifact review.
