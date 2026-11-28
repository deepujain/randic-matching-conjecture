# Independent audit of the uniform one-half Randić remainder

Written 2026-11-28. **Verdict: PASS at the exact artifact below, using the exact accepted finite joint-incidence dependency.** The finite two-thirds-power schedule, every-prefix cumulative-loss estimate, stronger mass bootstrap, final actual-deficit calculation and all-F extension reconstruct correctly. No mathematical correction is requested.

This is an independent symbolic mathematical audit, not formal verification, external human peer review or literature-priority assessment. The conclusion is the stated universal absolute `O(F^(1/2))` remainder at the sharp leading coefficient. It does not establish optimality of the remainder exponent or a universal one-third correction. Parent integration and publication remain separate.

## Exact artifacts and boundaries

Audited `overnight-randic-half-remainder.md`, SHA-256:

`17b1e74921b03af533c28e27f47737f2e20ab3d198b2911326a63f64ef32132f`.

The complete source was read and compared with its finite joint input `overnight-randic-joint-incidence.md`, SHA-256 `65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17`, independently audited by this reviewer in the preceding assignment. The weighted tail is the accepted finite tail from `overnight-randic-adaptive-remainder.md`, SHA-256 `aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61`, also directly read and audited in earlier assignments. The proof does not rely on the qualitative rectangle theorem as a numerical convergence rate.

Only this review was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, source/core edit, compilation, publication, commit, contact or delegation was performed.

## 1. Input hypotheses and initialization

The restriction to `R<=K_*F^(2/3)` is a valid dichotomy, since the complementary class already exceeds the desired leading expression. `m<=18F^(4/3)` follows from the original finite edge estimate and `K_*<3`.

The constants are fixed independently of the graph: `M_0=10^8`, `G_0=10^12`, `A=G_0^4` and `F_0=A^12=10^576`. In particular `F>=F_0` is stronger than the finite joint input's `F>=M_0^30`. At every current cutoff, that input requires `1<=s<=F^(1/6)` and cumulative original loss `ell<=F/M_0^2`. The proof keeps both requirements explicit and later establishes them by induction, rather than assuming near-full mass because it is desirable.

The original-degree counting restriction at `D_0=F^(1/2)` removes at most `2m/D_0<=36F^(5/6)`. Normalized loss starts at most 36. No induced graph or auxiliary matching is substituted for the fixed original optimum. The hub threshold remains fixed within the graph's schedule, while the retained matching and its loaded-volume quantities are updated at each restriction.

## 2. Tail recurrence and all original losses

Under the joint-input hypotheses, the finite bounds `T<=m`, `Y<=3m`, `f>=F/2`, and `eta<1/2` imply exactly

    T/f<=36F^(1/3),
    12Y^2/[(1-eta)f^2]<=279936F^(2/3).

Thus every next multiplier at least 288 satisfies the weighted tail condition. Substitution of the joint slack bound gives newly removed mass at most

    1679616ell/s_next
      +2799360sqrt(M_0)F^(5/6)sqrt(s)/s_next.

Both constants are below `G_0`: the second is `27993600000` after evaluating the exact square root of `M_0`. Normalizing by `F^(5/6)` and adding the entire previously removed mass yields the stated recurrence

    L_next<=(1+G_0/s_next)L+G_0sqrt(s)/s_next.

The coefficient of L pays the dependence of the current slack on previous original losses. The proof never resets the mass allowance, restores deleted weights, or confuses fractional matching mass with the number of exceptional edges.

## 3. Finite schedule and uniform reverse sums

The initial multiplier is `s_0=F^(1/6)>=A^2`. Repeated replacement by `s^(2/3)` while above `A^(3/2)` terminates after finitely many steps, as shown by the explicit finite powers of `s_0`. Its final intermediate value lies in `(A,A^(3/2)]`, because the preceding value exceeded `A^(3/2)`. Appending the last cutoff A decreases the threshold again. Every current s lies between one and `F^(1/6)`, and every next multiplier exceeds 288.

For each intermediate step, `sqrt(s)/s_next=s_next^(-1/4)` exactly. Reading its endpoints backward gives `s_J^((3/2)^r)`. Bernoulli's inequality `(3/2)^r>=1+r/2` proves the two finite-sum bounds by comparison to the stated infinite geometric series:

    sum_intermediate 1/s_next<=1/(A-sqrt(A)),
    sum_intermediate sqrt(s)/s_next<=1/(G_0-sqrt(G_0)).

The final step contributes `1/A` and at most `1/G_0`, since its starting value is at most `A^(3/2)`. Hence every prefix has reciprocal sum below `3/A` and total G_0-weighted forcing below three. These sums are nonnegative, so the same whole-schedule bounds apply to all prefixes without knowing how many intermediate stages occur.

The recurrence product is below `exp(3G_0/A)=exp(3/G_0^3)<3`. Unrolling a valid finite prefix therefore gives `L<3(36+3)=117`, uniformly in its length, F and the graph. Infinite series only bound finite sums; no infinite restriction process or passage through uncontrolled stage constants occurs.

## 4. Stronger all-prefix mass bootstrap

The joint input requires more than `f>=F/2`. The threshold calculation establishes

    F^(1/6)>=A^2=G_0^8>117M_0^2.

Consequently the initial bound `ell_0<=36F^(5/6)` already gives `ell_0<F/M_0^2`. Assuming this stronger property before one restriction permits the joint estimate and weighted-tail recurrence at that stage. The valid-prefix result then gives `ell_next<117F^(5/6)<F/M_0^2`. Finite induction establishes the property before every subsequent use of the input, including at the terminal cutoff.

The full range, positivity and tail requirements are therefore verified before invocation. In particular all loads and degrees remain original, the graph and its index remain fixed, and every cumulative loss is measured from the same original optimum. The proof does not validate an early step by assuming its final conclusion.

## 5. Actual deficit and the negative slack term

The final step correctly uses the definition of E_0 rather than treating its upper bound as a deficit bound. Rearrangement gives

    Def<=3ell F^(-1/3)+3F^(2/3)(eta+delta)+2L_0-E_0.

The factor loss follows from the same finite fractional-power product inequality, and `2kappa^2L_0<=2L_0`. The retained `-E_0` is essential.

The accepted joint hub count gives

    3F^(2/3)delta=3h/M_0
       <=6D/M_0+(6C_inc/M_0^2)E_0.

Since `6C_inc/M_0^2<1` and `E_0>=0`, combining these expressions leaves a nonpositive coefficient of E_0, which can be discarded in the upper bound. This justifies the actual-deficit estimate without another independently charged coarse hub envelope.

For the remaining terms,

    F^(2/3)eta=F^(1/2)sqrt(s/M_0),
    L_0=sqrt(M_0)F^(1/2)sqrt(s),
    D/M_0<=F^(1/2)sqrt(s)/M_0.

The last inequality holds over the stipulated cutoff range. Their coefficients are bounded by `5sqrt(M_0)` as stated. At `s=A`, cumulative loss below `117F^(5/6)` contributes `351F^(1/2)`, and the scale term contributes `5sqrt(M_0A)F^(1/2)`. Thus the explicit large-F coefficient `351+5sqrt(M_0A)` is correct.

## 6. Universal quantifiers and limits

For `0<F<F_0=A^12`, the ratio of the leading term to `F^(1/2)` is below `3A^2`; `R>=0` therefore covers that interval after adding `3A^2` to the coefficient. The above-leading class satisfies the final inequality automatically, and `F=0` is immediate. All constants are absolute; graph order and the number of stages may vary without changing them.

The accepted joint-incidence dependency supplies additional original-graph information beyond the separate-envelope barrier, so this conclusion does not contradict that barrier. No claim is made that the one-half exponent is best possible; the known family only forces at least one-third order. Historical novelty, manuscript integration, rendering and publication are outside this audit.

## Disposition

PASS at the recorded exact source, with its accepted finite dependencies. The artifact proves the stated universal absolute one-half remainder through a completed finite schedule, preserving all original matching loss and using a noncircular stronger bootstrap. No correction is requested. Source rehash and whitespace validation accompany handoff.
