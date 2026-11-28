# Independent manuscript audit of the uniform endpoint Randić theorem

Written 2026-11-28. **Verdict: PASS at the exact manuscript hash below.** The changed abstract and Theorem `quantR` correctly state an absolute `O(F^(8/15))` remainder. The manuscript's compressed endpoint proof preserves the audited finite inputs, explicit cumulative-loss recurrence, uniform stage control, bootstrap and all-F extension. No mathematical correction is requested.

This is an independent symbolic integration audit, not formal verification, external human peer review, PDF layout certification or literature-priority assessment. The harmonic proof and other unchanged manuscript results are outside this assignment. Native and terminal compilation were reported by the integrator and were not rerun or certified here.

## Exact artifacts and read boundary

Audited `manuscript.tex`, SHA-256:

`a4e4f8147962862060de828e00f129e034583d479fa551b809efc26073a6f5a8`.

The mathematical reading initially used hash `aeca6825486f439fae6eca572c0c89e092463758fd9437cf3b87b7cec36472ad`. The integrator then removed the single page-break command immediately before the bibliography. Restoring precisely that command in memory reproduces the initial hash exactly; the final artifact above therefore has identical mathematical content. No file was edited to perform this check.

Compared its endpoint integration directly with the previously read and independently audited source `overnight-randic-endpoint-remainder.md`, SHA-256:

`93338550c5f69dcabc70ab5dbb3cc2f96564c875ea06e7804b088976f77f5cf4`.

The earlier manuscript quantitative integration audit covered the retained-surplus and weighted-tail subsection before this replacement. For this assignment I read the full present subsection, its abstract assertion, the preceding original-degree paid proof and the ensuing known-family remainder statement. The finite source dependencies remain the retained-surplus ledger `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f` and adaptive debt/tail source `aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61`, already directly reread in the preceding endpoint audit.

Only this review was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, manuscript or other core/source edit, compilation, publication, commit, contact or delegation was performed.

## 1. Finite input compatibility

The subsection consistently uses original graph degrees, original threshold hubs, and restrictions of a feasible matching inside the original low-degree set. It preserves the endpoint exception identity and its relative bound `epsilon_0<=eta U`. The unused-edge baseline minus the finer cross-inflation factor gives exactly the stated nonnegative `Z`, including its `c_v=0` case. No used coefficient has also been offered as unused payment.

The loaded-volume estimates `2T<=W<=Y` and `Y<=3m`, and the Cauchy estimate `S_0^2<=8L_0ZY`, are unchanged in content and correct. Positive retained mass ensures positive `T,W,Y`; no positive cross count is needed. The square-completed finite inequality and its scalar minimum retain the correct factors `A_0^(1/3)kappa^(2/3)` and additive `2kappa^2L_0`.

The debt inequalities still follow by retaining `g=U-f^2/T` and `J=W-2T`: the domain `0<=J<Y` follows from `2T>0`. The exact two weighted moment identities and the threshold split at `M/4` justify the pointwise tail indicator coefficient sixteen. Using `T<=Y/2` yields the compressed coefficient twelve precisely. The new iteration invokes this same tail bound and has not substituted a qualitative stability claim or an unweighted edge-count estimate.

## 2. Absolute scales and slack constant

The restriction `R<=K_*F^(2/3)` loses no difficult graphs. From `m<=2R^2` and `K_*<3`, the uniform edge bound `m<=18F^(4/3)` follows. For the manuscript's `D=F^(1/3)s` and `B=F^(11/15)s^(-1/5)`, the stated range `A<=s<=F^(2/15)` gives

    eta<=F^(-3/25),     delta<=36F^(-2/25),
    sqrt(DB)=F^(8/15)s^(2/5),     F^2/B^2=sqrt(DB).

Also `D<=F^(7/15)<B` and `B>=F^(2/3)` hold at the explicit large-F threshold. Taking `A=G_0^5`, `G_0=10^8` and `F>=A^15` makes both positivity errors strictly smaller than one-half uniformly along the schedule.

The fractional-power product inequality bounds the leading-coefficient loss by `eta+delta+ell/F`. Substituting `ell=F-f` retains every part of original mass removed before the current stage. The two scale estimates `F^(2/3)eta<=L_0` and `F^(2/3)delta<=36L_0` then give the precise volume coefficient `3+108+2=113` in `endpointslack`. This is the same nonnegative slack as in the debt and tail inequalities.

## 3. Tail coefficients and total original mass

Under the bootstrap assumption `f>=F/2`, feasibility gives `T<=m`, so `T/f<=36F^(1/3)`. The tail coefficient satisfies

    12Y^2/[(1-eta)f^2]
       <=12*54^2*8 F^(2/3)=279936F^(2/3).

Thus every next multiplier at least `288` obeys `M>=8T/f`. Multiplying the two slack terms through the tail inequality gives exactly `839808ell/s_next` and `31632768F^(13/15)s^(2/5)/s_next`. Both numerical constants are smaller than `G_0`.

The displayed recurrence adds the previous total loss before normalizing by `F^(13/15)`. Its factor `(1+G_0/s_next)L` consequently counts all earlier removed matching mass; no stage restores or forgets edges. The initialization `D_0=F^(7/15)` removes at most `2m/D_0<=36F^(13/15)` by original high-degree vertex counting. The fixed graph, its index and its original optimum remain the same across all repartitions and restrictions.

## 4. Growing finite stage count and bootstrap

The initial normalized cutoff satisfies `s_0>=A^2`. Repeated square roots while above `A^2` terminate after finitely many stages. If at least one such step is taken, the final intermediate value belongs to `(A,A^2]`; when `s_0=A^2`, the manuscript explicitly handles the empty intermediate sequence. The appended final step goes to `A`. Every cutoff decreases and remains within the scale range already used.

Reversing the intermediate endpoints produces `s_J^(2^r)`. With `2^r>=r+1`, their reciprocal sum is at most `1/(A-1)` and their forcing sum is at most `1/(G_0-1)`. The final step contributes `1/A` and at most `1/G_0`. Hence each prefix has the same finite upper sums as the whole sequence, independent of the stage count.

The product of recurrence factors is bounded by `exp(3G_0/A)<3`, and the total normalized forcing is below three. Unrolling therefore proves `L<117` for every valid prefix. This estimate is usable inductively: initialization has `f>=F/2`; a valid next application of the tail bound gives the next prefix bound; and `117F^(13/15)<F/2` follows from `F^(2/15)>=A^2>234`. It therefore establishes the hypothesis needed at each following stage. This is a finite all-prefix bootstrap, not a circular assumption or an uncontrolled limit of fixed-stage constants.

## 5. Final coefficient, all-F extension and statement strength

At `D=AF^(1/3)`, the manuscript combines `ell<117F^(13/15)` with the same finite coefficient-loss estimate to obtain

    R>=K_*F^(2/3)-[351+113A^(2/5)]F^(8/15)

for `F>=A^15`. The coefficient `351=3*117` and exponent are correct. All constants are absolute because the bounded-ratio class, scale constants, prefix sums and amplification were fixed uniformly before the graph was chosen.

The manuscript explicitly adds `3A^2` to cover the bounded remaining interval. For `0<F<A^15`, `F^(2/15)<A^2`, so `K_*F^(2/3)<3A^2F^(8/15)`; `R>=0` indeed suffices on that interval. The complementary above-leading class and `F=0` have also been handled. Thus the all-finite-graph quantifier in `quantR` is justified without bounding the graph order or enumerating finitely many graphs.

The abstract's absolute endpoint remainder agrees with this proof. The ensuing known-family statement retains the necessary correction order `F^(1/3)` and explicitly leaves sufficiency at that order open. It does not mistake the achieved `8/15` exponent for the optimal remainder. The preceding weaker `3/5` theorem remains a valid earlier step whose error is subsequently improved. No novelty or external-review assertion is added by this integration audit.

## Disposition

PASS at the recorded manuscript hash. The integration faithfully strengthens the earlier epsilon remainder to the independently audited absolute endpoint theorem, with all original-mass accounting and uniform-iteration hypotheses intact. No mathematical repair is requested. PDF rendering, harmonic proof, historical novelty and publication state remain separate. Source rehash and whitespace validation accompany handoff.
