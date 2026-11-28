# Second independent audit: uniform endpoint Randić remainder

Reviewed 2026-11-28. Verdict: **PASS** for the uniform endpoint theorem

    R>=[3/2^(1/3)]F^(2/3)-O(F^(8/15))

with an absolute constant.

Exact source: `overnight-randic-endpoint-remainder.md`, SHA-256
`93338550c5f69dcabc70ab5dbb3cc2f96564c875ea06e7804b088976f77f5cf4`.

This audit was conducted independently of the first endpoint review. Numerical/search diagnostic usage **0 seconds**, literature queries **0**. Only this assigned review and the separately requested manuscript-review hash refresh are written; no mathematical source or core edit, publication, commit, or delegate is used.

## Plan and accepted inputs

1. Check the finite paid slack and weighted tail input, including positivity and scale.
2. Derive the explicit total-loss recurrence and verify its constants.
3. Check finite termination, all reverse-schedule sums, and every-prefix amplification uniformly in stage count.
4. Verify the retained-mass bootstrap, final natural-scale cutoff, and universal endpoint deduction.

All four checks pass. The two directly read input hashes agree with those cited in the candidate:

- `overnight-randic-remainder-frontier.md`: `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`.
- `overnight-randic-adaptive-remainder.md`: `aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61`.

The parent owns integration and publication. The project adapter is absent; this review does not claim adapter or runtime graph validation.

## Finite slack and tail hypotheses

The restated paid slack is exactly the accepted retained-surplus certificate, with `eta=sqrt(D/B)`, `delta=h/B`, and additive term `2(1-delta)sqrt(DB)`. The tail input requires `f>0`, `eta<1`, `delta<1`, and `M>=8T/f`. It counts retained matching mass; losses preceding the current retained matching must be added separately.

For completeness, the accepted debts give `g<=E/(1-eta)` and `J<=EY^2/[2(1-eta)f^2]`. Together with `T<=Y/2`, they imply

    (16/M)(J+T^2g/f^2)
       <=12EY^2/[(1-eta)f^2M].

Thus the tail constant used in the source has the correct normalization. The no-cross-edge case is permitted by the original surplus certificate and introduces no division by `c`.

## Current-cutoff scales and the slack upper bound

On the class `R<=K_*F^(2/3)`, `m<=18F^(4/3)` is valid. With `D=F^(1/3)s` and `B=F^(11/15)s^(-1/5)`, the full range `A<=s<=F^(2/15)` implies

    D<=F^(7/15),   B>=F^(53/75)>=F^(2/3),
    eta<=F^(-3/25),   delta<=36F^(-2/25).

In particular `D<B` in the stated large range. The balanced identity `F^2/B^2=sqrt(DB)` is exact. Also `F^(2/3)eta<=sqrt(DB)` follows from `B>=F^(2/3)`, and `F^(2/3)delta<=36sqrt(DB)` follows by counting original high-degree vertices.

For `0<=ell=F-f<=F`, the fractional-power product loss is at most `eta+delta+ell/F`: each power of a number in `[0,1]` with exponent at most one is at least that number. Consequently

    E<=3ell F^(-1/3)+113F^(8/15)s^(2/5).

The coefficient 113 is the sum `3+108+2`. This bound depends on the actual cumulative lost mass and is uniform over the entire cutoff interval.

## Explicit recurrence verified

Under `f>=F/2` and `eta<=1/2`, the elementary bounds give `T/f<=36F^(1/3)` and

    12Y^2/[(1-eta)f^2]<=279936F^(2/3).

Indeed `Y<=3m<=54F^(4/3)` and the denominator is at least `F^2/8`. Therefore `s_next>=288` suffices for the tail condition. Substituting the slack bound gives coefficients `3*279936=839808` and `113*279936=31632768`, both below `G=10^8`.

Adding the new retained tail to all earlier losses gives precisely

    L_next<=(1+G/s_next)L+G s^(2/5)/s_next,
    L=ell/F^(13/15).

Every restriction uses original degrees and the same original optimum. Earlier losses cannot reappear or be silently reset; the recurrence correctly retains them through the factor multiplying `L`.

## Finite schedule and uniform stage-count control

With `A=G^5` and `F>=A^15`, the initial normalized cutoff is `s_0>=A^2`, and the initial restriction loses at most `36F^(13/15)`. Repeated square roots terminate after finitely many steps. If there are intermediate steps, their last endpoint lies in `(A,A^2]`; if `s_0=A^2`, the intermediate sequence is empty. The appended final cutoff `A` therefore never increases the cutoff.

Reversing the intermediate sequence expresses its endpoints as `s_J^(2^r)`. The elementary inequality `2^r>=r+1` bounds the reciprocal sums by geometric series. Thus the source's two estimates hold for every finite stage count:

    sum_intermediate 1/s_next<=1/(A-1),
    sum_intermediate s^(2/5)/s_next<=1/(G-1).

The second uses the exact intermediate identity `s^(2/5)/sqrt(s)=s_next^(-1/5)`. The final step contributes `1/A` to the first sum and at most `1/G` to the second. Therefore the full sums, and all prefix sums, obey

    sum 1/s_next<3/A,
    G sum s^(2/5)/s_next<3.

The finite product amplification is consequently below `exp(3/G^4)<3`. Unrolling the recurrence, with nonnegative terms, proves for every valid prefix

    L<3(36+3)=117.

There is no constant depending on the number of stages in these estimates. No infinite iteration or limit exchange is used.

## Bootstrap and final endpoint

The initial loss bound establishes `f>=F/2`. Assuming this before one restriction makes the finite recurrence valid; the prefix bound then gives `ell_next<117F^(13/15)`. Since `F^(2/15)>=A^2>234`, this implies `f_next>F/2` and closes the induction. This argument does not assume the final retained mass to justify an earlier step.

For every current cutoff, the displayed global bounds give `eta<1/2` and `delta<1/2`. Every next cutoff has multiplier at least `A>288`, so `M>=8T/f`, including the final cutoff `A F^(1/3)`. Thus the use of a constant-multiple natural degree scale at the endpoint is explicitly paid for, rather than inferred from a strict power gap.

At the final cutoff, the actual loss is below `117F^(13/15)`, while `sqrt(DB)=A^(2/5)F^(8/15)`. The same finite product-loss estimate gives

    R>=K_*F^(2/3)-[351+113A^(2/5)]F^(8/15).

All constants are absolute. The complement of the bounded-ratio class already exceeds the leading expression. Enlarging the constant handles bounded positive `F`, and `F=0` is immediate. Hence the claimed uniform endpoint error follows without taking a limit inside any earlier `O_k` statement.

## Exact scope and delivery

No correction is required. The proof attains exponent `8/15`; it does not claim an exponent below that value, an optimal remainder, a zero-error finite bound, a graph classification, or historical novelty. It does not use qualitative rectangle side sizes to manufacture a quantitative rate. Every degree and index remains associated with the original graph.

The essential new ingredient is uniform summability of both recurrence amplification and forcing along a finite square-root schedule. This supplies the stage-count control that was deliberately absent from the earlier fixed-stage theorem. Any source change requires renewed exact-artifact review.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "second endpoint audit 93338550c5f69dcabc70ab5dbb3cc2f96564c875ea06e7804b088976f77f5cf4",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Finite recurrence, uniform sums, bootstrap and endpoint reconstructed."], "limits": []},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned reviews written."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Exact input hashes and symbolic checks of all new estimates."], "limits": ["No literature or numerical diagnostics."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current shared guidance and symbolic-only audit constraints followed."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Own second-review output; source and first review untouched."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Hash-bound audit delivered for parent integration."], "limits": ["No publication or core integration in this subtask."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed proof or recovery action arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Review distinguishes uniform prefix control from uncontrolled limiting constants."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Review contains mathematical reasoning and source identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Endpoint result, remaining one-third gap, and novelty boundary separated."], "limits": []}
  },
  "decision": "ready"
}
```
