# Independent audit: aggregate reciprocal-moment exception payment

Reviewed 2026-11-28. Verdict: **PASS**, with no required mathematical correction, for `overnight-randic-reciprocal-moments.md`, exact SHA-256:

    724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430

The aggregate exception inequality, explicit surplus expenditure, full-leading-coefficient remainder certificate, simultaneous debts, and stated scale bounds are valid under their respective finite hypotheses. The source does not complete a restriction schedule or prove a new universal exponent. A continuation must preserve the new gap coefficient and verify the positive-cross and other input conditions rather than treating this verdict as a universal schedule.

## Scope and completed plan

1. Read the exact source and its exact-exception and original-hub payment dependencies.
2. Reconstruct the exception partition, including every edge incident to a low-degree endpoint and all zero-load/cross cases.
3. Check surplus expenditure, square completion, scalar minimum, and simultaneous debt coefficients.
4. Recompute every explicit specialization constant and exponent, distinguishing retained mass from original matching loss.
5. Recheck the exact source hash and deliver only this report with a validated receipt.

All checks pass. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seeds none. Only this assigned review is written. No mathematical scripts, numerical processes, delegates, core/source edits, compilation, commits, publication, or novelty assessment were used. Hashing and receipt validation are metadata work. The project adapter is absent. The 20-minute budget is a bound, not a claimed duration.

Dependencies checked against the exact hashes named in the source:

- Matching exception: `b82265aa4c95e344ba7adc42d2d9ba67d76da4369866470b4f5ed9bde51fd229`.
- Weighted rows: `f0c6a5fcd445ce2e5a35404754efbbd4eba8d1f11bdb0e01fa57fe7f81c4aadb`.
- Original top-hub payment: `6edc500d0c66d969cd213071c0a87b57c59f49e62186ded8e0295e6b4a2e39f8`.

The weighted-row theorem is not required for the new exception proof or its scalar debt certificate; its later use remains subject to its own row hypotheses.

## Low original degree: the matching gap pays both endpoint shares

With `tau=T_m/f` and `x_e=sqrt(d_ud_v)`, expansion gives the exact identity

    sum_e z_e(x_e-tau)^2/(tau^2 x_e)
      =U-2f/tau+T_m/tau^2=U-f/tau=g.

If either endpoint has degree at most `2r`, while the other has degree at most `D`, then `x_e<=sqrt(2rD)=tau/2`. Its summand in the gap is at least one-quarter of its used index `z_e/x_e`. Summing over the set of such edges once bounds their total used index by `4g`.

The old exception of each retained edge is its used index times `[sqrt(d_u)+sqrt(d_v)]/(2sqrt(B))`, at most `eta`. The new exception is no larger endpoint by endpoint. Thus the entire new exception on this bad-edge set is at most `4eta g`; in particular it bounds all shares located at low-degree endpoints. A bad edge with two low endpoints contributes both endpoint shares to one edge exception and is counted once in the used-index bound. A bad edge with one low endpoint also causes no omission. Its high-endpoint share can be bounded again in a later endpoint class, which only relaxes the total upper bound; no extra factor is needed for the low-endpoint payment itself.

This verifies the potentially delicate matching-support boundary in Section 1, without transferring matching mass or assuming that low-degree vertices have integral loads.

## Exhaustive remaining endpoint classes and explicit surplus expenditure

Every loaded vertex not in the first class has `d_v>2r`. Partition those vertices by `c_v<r` or `c_v>=r`.

If `c_v<r`, then `q_v>d_v/2`. The new exception is at most the old endpoint exception, so its ratio to the exact surplus summand is at most

    ell_v(sqrt(d_v)+sqrt(c_v))^2/q_v^2
      <=16ell_v/d_v<8/r.

This proves the small-cross-class expenditure. At `c_v=0`, it is still valid, with `alpha=lambda=0`; there is no division by cross degree in this argument.

For the remaining class `c_v>=r>0`, split the endpoint exception into its two defining nonnegative components. The actual original cross weight at that nonhub vertex is `R_(X,v)=c_v lambda_v/sqrt(d_v)`. Since `ell_v alpha_v<=1` and `c_v>=r`,

    ell_v alpha_v lambda_v/(2sqrt(d_v))
       <=R_(X,v)/(2r).

Summation counts each cross edge once at its nonhub endpoint and gives exactly the aggregate allowance `R_X/(2r)`. No pointwise lower degree bound for individual hubs is substituted.

Positive load implies an internal matching neighbor, hence `q_v>=1`. Therefore the exact identity for the other component, `(ell_v/q_v)Z_v`, has a positive denominator. For `q_v>Q` it is at most `Z_v/Q`. For `q_v<=Q`, using `1-alpha_v<=q_v/d_v` and `d_v>=c_v>=r` gives at most `ell_v Q/[2sqrt(B)r^(3/2)]`. The total load over this subset is at most `2f`, proving the source's second additive term with its stated factor.

Adding the endpoint classes yields precisely

    epsilon<=4eta g+R_X/(2r)
               +fQ/[sqrt(B)r^(3/2)]+(8/r+1/Q)Z.

The same `Z` appears in both relaxed class allowances, but the total expenditure is explicitly their sum `rho Z`; it is not subsequently retained with coefficient one. Zero-load vertices contribute no exception. Isolates are omitted. If all cross edges vanish, this aggregate inequality still makes sense: the first two endpoint classes cover the loaded vertices, and the large-cross class is empty.

## Full-leading-coefficient and simultaneous debt certificate

Start from the accepted exact-exception inequality

    R>=U+X_tilde+R_HH+Z-epsilon.

Substituting the aggregate upper bound and using `U=f^2/T_m+g` leaves

    R+epsilon_0>=f^2/T_m+(1-4eta)g
                         +X_tilde+R_HH+(1-rho)Z.

Thus the leading scalar matching term retains coefficient one. Paying with a portion of `g` does not justify multiplying `f^2/T_m` by the same reduced coefficient. Conversely, no second copy of `g` is retained: its available coefficient is exactly `a=1-4eta`.

For `c>0`, the accepted original-hub payment gives `X_tilde+R_HH+P>=sqrt(c)+lambda_H g_sp/(2sqrt(c))`. It uses `R_HH` once in `P`; no independent copy is also claimed. Its original-volume bound does not require an additional `h/B<1` assumption.

Under `4eta<=1` and `rho<1`, one has `0<=a<=1` and `beta=1-rho>0`. The same surplus estimate gives `beta Z>=beta S^2/(8L_0Y)`. Setting `t=S/sqrt(Y)`,

    sqrt(c)+beta Z>=sqrt(Y)-t+beta t^2/(8L_0)
                    >=sqrt(Y)-2L_0/beta.

The completion cost is exactly `2L_0/(1-rho)`, not `2L_0`. Its completed-square remainder is nonnegative.

The exact identity `2T_m=Y-(J+K)>0` then gives

    f^2/T_m>=2f^2/Y+2f^2(J+K)/Y^2.

Subtracting the scalar minimum of `2f^2/Y+sqrt(Y)` proves exactly source (7), with all three debts simultaneous:

    E_new>=a g+2f^2(J+K)/Y^2
                     +lambda_H g_sp/(2sqrt(c))>=0.

The scalar minimum is `K_*f^(2/3)` with no relative matching-loss factor. All discarded terms, including the completed square and scalar-minimum gap, are nonnegative under the stated hypotheses.

The source correctly restricts this spectral certificate to `c>0`. Its `P`, `lambda_H` spectral debt, and divisions by `sqrt(c)` are not defined by simply substituting `c=0`. Acceptance of the aggregate exception inequality in the zero-cross case must not be used to bypass this separate condition in a continuation.

For later tail estimates, `g<=E_new/a` is available only if `a>0`. At `4eta=1`, the gap coefficient is zero, and (7) supplies no finite bound for `g` by division. For example, maintaining `4eta<=1/2` gives `a>=1/2` and preserves a usable gap debt; this must be checked at each actual retained state. The old slack definition and its old gap coefficient cannot silently be reused.

## Explicit scales and original matching loss

In the bounded-ratio class, `U<=R` and used Cauchy give `tau>=f/R>=F^(1/3)/6`. For `D=d_0 F^(1/3)`, this proves `r>=F^(1/3)/(288d_0)`. Substituting `R_X<=R<3F^(2/3)`, `f<=F`, `B=T_0F^(3/5)`, and `Q=4` gives exactly

    epsilon_0<=432d_0F^(1/3)
       +4(288d_0)^(3/2)T_0^(-1/2)F^(1/5),
    rho<=2304d_0F^(-1/3)+1/4.

The condition `F^(1/3)>=9216d_0` gives `rho<=1/2`. The separate condition `4sqrt(d_0/T_0)F^(-2/15)<=1` is exactly `4eta<=1`. Together with the inherited `c>0` condition and an actual retained matching, these validate the certificate. Since `L_0=sqrt(d_0T_0)F^(7/15)` and `2L_0/beta<=4L_0`, the retained-deficit specialization (8) is correct.

For `f>=F/2`, integration of the derivative of `K_*x^(2/3)` over `[f,F]` bounds the original-mass correction by

    K_*(F^(2/3)-f^(2/3))
      <=K_*(2/3)(F/2)^(-1/3)(F-f)
       =2(F-f)F^(-1/3).

The constant two is exact for that endpoint derivative bound. Thus old accumulated loss of order `F^(5/6)` still contributes order `F^(1/2)` and cannot be discarded.

With variable `D=F^(1/3)s`, the same calculation gives the stated two terms `432sF^(1/3)` and a constant times `s^(3/2)F^(1/5)`. On `1<=s<=F^(1/5)`, division by `F^(7/15)sqrt(s)` leaves factors `sqrt(s)F^(-2/15)<=F^(-1/30)<=1` and `sF^(-4/15)<=F^(-1/15)<=1`. Both uniform comparisons are valid. Choosing the maximal `s` in the lower bound for `r` and upper bound for `eta` gives genuine sufficient positivity conditions, but the source does not claim those conditions free of a retained-state induction.

Finally `2m/D<=36F^(4/3-8/15)=36F^(4/5)` at the proposed initial cutoff. This is only raw initialization. The cited possible cap on `P` is an explicitly conditional additional input, not proved by the reciprocal-moment estimate. Every loss recurrence, prefix condition, positive-cross check, graph cap, and tail denominator remains to be verified by a later schedule.

No required correction was found. This PASS concerns the exact finite source and its stated conditional scales, not an unprovided universal continuation or novelty claim.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "reciprocal moment audit 724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Exhaustive exception partition, bad-edge factors, surplus expenditure, cross payment, square completion, simultaneous debts and scale constants reconstructed."], "limits": []},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned review written; finite source acceptance separated from a future universal schedule."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Exact source and dependency hashes checked; all new finite inequalities verified symbolically."], "limits": ["No numerical, literature or compilation work."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current canonical guidance read and bounded symbolic-only no-delegation task followed."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Unique review output; candidate and core untouched."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Exact-hash verdict with positive-cross and strict gap-coefficient continuation boundaries delivered."], "limits": ["No integration or publication in this assignment."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed proof or repair action arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Records why additive gap payment preserves the scalar coefficient and why later tails must retain a positive new gap coefficient."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical content and artifact identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Finite PASS kept separate from uniform-rate, schedule, original-loss and historical-priority claims."], "limits": []}
  },
  "decision": "ready"
}
```
