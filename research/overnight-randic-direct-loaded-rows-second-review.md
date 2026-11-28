# Second independent audit: direct loaded-row payment

Reviewed 2026-11-28. Verdict: **PASS** for the finite direct row lemma, its weaker-hypothesis absorption and actual-deficit estimate, and its input compatibility with the existing half-power schedule.

Exact source: `overnight-randic-direct-loaded-rows.md`, SHA-256
`9c459555ea3b28c82031cf80913cb55662fb0b68f15f79b3e4a0456b6eb12caf`.

Schedule checked for compatibility: `overnight-randic-half-remainder.md`, SHA-256
`17b1e74921b03af533c28e27f47737f2e20ab3d198b2911326a63f64ef32132f`.
The independent mathematical verdict here concerns the direct-row source. The schedule comparison checks replacement of its input interface, without claiming a new independent audit of its whole proof or a new universal exponent.

## Plan and scope

1. Check actual partial loads and every row, including rows with no loaded neighbors.
2. Verify original and auxiliary degree roles, the exact cross-load defect, and its paid-debt interface.
3. Reconstruct all finite constants under `M>=400`, `F>=1`, `f>=F/2`, including the actual deficit.
4. Compare numerical slack and tail inputs with the existing half-power schedule.

All four checks pass. Only this assigned review file is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, source/core edit, publication, commit, compilation, or delegate. The project adapter is absent; integration remains with the parent.

The accepted joint source `65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17` supplies the cross-load debt. The directly checked positive-surplus source is `overnight-randic-remainder-frontier.md`, SHA-256 `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`.

## Every-row calculation with partial loads

For each threshold hub, `a_u=d_N(u)` is its degree in the auxiliary bipartite cross graph. For a nonhub, the auxiliary degree is `d_H(v)`. These are the denominators defining `R_B`; they are not substituted for original degrees inside the retained matching moments.

On every actual cross edge both auxiliary endpoint degrees are positive. Multiplying its positive contribution by `ell_v in [0,1]` weakens the full sum. If `ell_v>0`, original support gives `d_H(v)<=d_v<=D`. Consequently the two inequalities in source (2) hold, including arbitrary fractional loads and zero-load columns.

The identities `C_u=sum_(v in N(u) intersect N)ell_v`, `k_u=a_u-C_u>=0`, and `sum k_u=K` are exact. If all `a_u>=a>0`, then

    sum_u C_u/sqrt(a_u D)
      =D^(-1/2)sum_u[sqrt(a_u)-k_u/sqrt(a_u)]
      >=h sqrt(a/D)-K/sqrt(aD).

The signs are correct because `k_u>=0` and `1/sqrt(a_u)<=1/sqrt(a)`. Rearrangement proves `h<=R_B sqrt(D/a)+K/a`.

An unloaded row has `C_u=0` and `k_u=a_u`; its incidence is charged to `K`, not omitted. Its individual relaxed right-hand contribution may be negative, which is valid for a lower bound. No saturation assumption on loaded columns is used. If `h=0`, `R_B=K=0` and the conclusion is immediate.

For a threshold hub, original degree `d_u>B` and at most `h-1` internal hub neighbors give `a_u>B-h+1`. Under `h<=B/2`, `a=B/2` is a positive lower bound. This proves the all-row estimate (4). The auxiliary zero-cross case is consistent: with `h<=B/2`, a hub with no cross neighbors would have `d_u<=h-1<B`, a contradiction. Thus `c=0` forces `h=0` in this specialization.

## Cross-load debt and original-degree ledger interface

The source retains the same original-degree quantities `U,T,S,W,Y,J,g` and the same paid slack as the accepted ledger. Since `W=C_load+S` and `Y=c+S`, one has `2T=Y-(J+K)>0`. Therefore

    U>=g+2f^2/[Y-(J+K)]
      >=g+2f^2/Y+2f^2(J+K)/Y^2.

The paid square completion, using only `R_B>=sqrt(c)` and allowing `c=0`, gives `E_0>=A_0g+2A_0f^2(J+K)/Y^2`. Hence the `K` bound used in the row estimate is justified with its exact factor two. Separately the nonnegative paid terms give `R_B<=R/kappa`. Neither step requires spectral-gap control, rounding, or a positive lower bound on cross-edge count.

## Finite absorption and constants

Under the displayed hypotheses, `m<=18F^(4/3)`. Thus `delta<=36/M^2<1/2`. The cutoff range gives `eta<=M^(-1/2)F^(-1/12)<=M^(-1/2)<1/2` and `D<B`, including the endpoint `F=1`. Hence `A_0>=1/2`, `kappa>=1/sqrt(2)` and `h<=B/2` before the row lemma is invoked.

With `Y<=54F^(4/3)` and `f>=F/2`, the debt gives

    K<=11664F^(2/3)E_0.

Indeed `54^2=2916`, and `2A_0f^2>=F^2/4`. Combining this with `R_B<=3sqrt(2)F^(2/3)` in (4) gives exactly

    h<=6F^(1/2)sqrt(s/M)+(23328/M)E_0.

Multiplying by `3/M` produces the feedback coefficient `69984/M^2`. The slack definition and product-loss inequality therefore give source (7). At `M=400`, `69984<400^2/2=80000`, so absorption with factor two is valid for all larger `M` as well. Dividing the remaining coefficient by `sqrt(M)` reduces its bound to `3/M+18/M^2<=3`, already valid for `M>=3`. This proves

    E_0<=6ell F^(-1/3)+10sqrt(M)F^(1/2)sqrt(s)

on the full stated range, with neither `F>=M^30` nor the stronger small-loss assumption from the rectangle proof.

For the actual deficit, retaining the exact negative `-E_0` term is essential. Substitution of the row bound leaves coefficient `-(1-69984/M^2)` on the slack, which is nonpositive. Dropping that term and applying the same coefficient estimate yields exactly

    K_*F^(2/3)-R
      <=3ell F^(-1/3)+5sqrt(M)F^(1/2)sqrt(s).

This is a genuine deficit bound under the retained-matching hypotheses. It is not inferred merely from an upper bound on `E_0`.

## Compatibility with the existing half-power schedule

Yes: with its existing `M_0=10^8`, the half-power schedule can use this source as a simpler input **without changing its recurrence, cutoff schedule, constants, or all-F extension**.

The slack estimate above is numerically identical to that schedule's source (6). Its retained tail bound uses the same `E_0`, `A_0`, `f`, `Y`, and condition `M_tail>=8T/f`. The direct input preserves `f>=F/2`, `A_0>=1/2`, and `Y<=54F^(4/3)`. Thus the tail prefactor `279936F^(2/3)`, recurrence coefficients `1679616` and `2799360sqrt(M_0)`, and enlarged `G_0=10^12` are unchanged.

The schedule already verifies a stronger retained-mass condition at every prefix, so in particular meets the weaker condition `f>=F/2`. Keeping its existing huge threshold and bootstrap is valid; no reoptimization is required. At its final `s=A` and `ell<117F^(5/6)`, the new direct deficit estimate immediately gives the same constant `351+5sqrt(M_0 A)`. Adding `3A^2` handles bounded masses exactly as before.

One proof-edit distinction matters: the direct structural hub bound does not pointwise imply the earlier formula `h<=2D+(23424/M_0)E_0`. A revised presentation must use the new direct deficit estimate for its final step, rather than claim that old structural inequality is unchanged. This is a substitution of the final input justification; it does not change the loss recurrence or resulting bound.

No correction to the reviewed direct-row artifact is required. It simplifies the established one-half proof route and leaves the separate rectangle structural results intact. No universal one-third remainder, improved exponent beyond the reviewed one-half result, or historical novelty is certified. Any source change requires renewed exact-artifact review.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "second direct-loaded-row audit 9c459555ea3b28c82031cf80913cb55662fb0b68f15f79b3e4a0456b6eb12caf",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Weighted every-row proof, K debt, weaker hypotheses, constants, deficit and schedule substitution checked."], "limits": []},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned review; schedule checked only for input compatibility."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Exact source hashes and symbolic reconstruction of all new inequalities."], "limits": ["No numerical or literature work."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current shared guidance and bounded symbolic-only no-edit task followed."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Own second-review output; candidate, schedule and core untouched."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Exact-source verdict and concrete schedule interface delivered for parent integration."], "limits": ["No publication or manuscript change in this task."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed proof or recovery action arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Records partial-load accounting and the final structural-bound versus deficit-input distinction."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical content and source identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Independent direct-source verdict distinguished from compatibility and universal-exponent scope."], "limits": []}
  },
  "decision": "ready"
}
```
