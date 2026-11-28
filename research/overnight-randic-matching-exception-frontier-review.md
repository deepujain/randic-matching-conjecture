# Independent audit: actual-neighbor matching exception

Reviewed 2026-11-28. Verdict: **PASS**, with no required mathematical correction, for `overnight-randic-matching-exception-frontier.md`, exact SHA-256:

    b82265aa4c95e344ba7adc42d2d9ba67d76da4369866470b4f5ed9bde51fd229

The exact identity retains the same old positive surplus, pays its improvement using nonnegative unused coefficients, and yields the finite effective-factor and mixed-moment estimates as stated. The sharp-family improvement is valid for both the feasible full-core matching and the literal restriction of an original optimum. No uniform improved rate or universal remainder exponent is established by this verdict.

## Scope and completed plan

1. Read the exact source and original used/unused and positive-surplus dependencies.
2. Recompute the cross inflation, unused endpoint remainder, and same-surplus identity.
3. Check zero-cross and zero-load cases, effective factor, and mixed moments.
4. Check the sharp family, original-optimum restriction, and pointwise stopping example.
5. Recheck hashes and deliver only this report with a validated quality receipt.

All checks pass. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seeds none. Only this assigned review is written. No mathematical scripts, numerical processes, delegates, core/source edits, compilation, commits, publication, or novelty assessment were used. Hashing and receipt validation are metadata work. The project adapter is absent. The 20-minute budget is a bound, not a claimed duration.

Dependencies were read directly and hash-checked:

- `overnight-randic-hub-credit.md`: `0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a`.
- `overnight-randic-remainder-frontier.md`: `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`.

## Exact cross inflation and unused contributions

For `c_v>0`, write the reciprocal hub sum as `c_v lambda_v`. Then

    c_v lambda_v(1/sqrt(c_v)-1/sqrt(d_v))
       =q_v sqrt(c_v)lambda_v/[sqrt(d_v)(sqrt(d_v)+sqrt(c_v))]
       =q_v alpha_v lambda_v/(2sqrt(d_v)).

This proves the exact formula for `Gamma_v`, rather than merely bounding it by the threshold. Original hub degrees strictly exceed `B`, so `0<=lambda_v<=1/sqrt(B)`. The parameter `alpha_v` is in `[0,1]`, and `chi_v` is a convex combination of the threshold reciprocal and this actual average. Hence its claimed range holds without any nearly uniform hub-degree assumption.

For every internal edge, feasibility gives `0<=z_e<=1`, and both original endpoint degrees are at most `B`. Therefore every summand in `Xi` is nonnegative. Summing actual unused weights over both endpoints gives exactly

    V=(1/2)sum_v(q_v-ell_v)/sqrt(Bd_v)+Xi.

The one-half factor is essential and correct: each internal edge appears at its two endpoints. The proof retains the full difference between actual unused weights and their threshold floor.

At a vertex with `c_v=0,d_v>0`, `alpha_v=lambda_v=0`, `chi_v=1/sqrt(B)`, and `Gamma_v=0`. At `q_v=0`, the retained load is also zero, and the same formulas have zero local contributions. Isolates are omitted from reciprocal sums, avoiding a `0/0` interpretation. Zero load alone imposes no false condition on `q_v` or `c_v`.

## The same surplus is retained exactly

The reciprocal identity

    1-alpha_v=q_v/(sqrt(d_v)+sqrt(c_v))^2

shows that the source's `Z_old` is exactly the surplus in the dependency, including at positive-degree vertices with no cross neighbors. It is not a second independent surplus.

For each nonisolated vertex, multiplying the non-`Xi` part of source (6) by `2sqrt(d_v)` yields

    q_v(1-alpha_v)/sqrt(B)
      -ell_v[(1-alpha_v)/sqrt(B)+alpha_v lambda_v]
      +(q_v-ell_v)alpha_v[1/sqrt(B)-lambda_v]
    =(q_v-ell_v)/sqrt(B)-q_v alpha_v lambda_v.

Thus `V-Gamma=Z_old-epsilon_new+G_unused+Xi` is exact. Every coefficient in `G_unused` is nonnegative: `q_v-ell_v>=0`, `alpha_v>=0`, and `1/sqrt(B)-lambda_v>=0`. In particular it uses the unused amount `q_v-ell_v`, while the matching exception retains the used amount `ell_v` separately.

Substituting `X=X_tilde-Gamma` into the original identity `R=U+V+X+R_HH` gives the stated exact paid identity. Dropping only `G_unused` and `Xi` proves (7). The original `R_HH` remains untouched. No part of `U` has also been spent as unused credit, and no additional hub-payment lemma is silently invoked.

If all cross edges are absent, the same local calculation remains valid with `alpha=lambda=0` and `epsilon_new=epsilon_old`; there is no positive-cross-edge prerequisite. Vertices with zero load still contribute their legitimate unused surplus and remainders.

## Effective factor and finite mixed moments

Since `chi_v<=1/sqrt(B)`, subtracting the exceptions gives exactly source (8), with a nonnegative improvement. Regrouping endpoint loads into matching edges gives

    epsilon_new=sum_e z_e/sqrt(d_ud_v)
                     *[sqrt(d_v)chi_u+sqrt(d_u)chi_v]/2.

Every retained endpoint has original degree at most `D`, so each bracketed factor is at most `sqrt(D/B)`. Positive matching mass gives `U>0`. Therefore the actual ratio `theta=epsilon_new/U` is well-defined and belongs to `[0,sqrt(D/B)]`, and (10) follows directly. This is a matching-specific ratio, not a newly proved uniform rate.

The old surplus estimate remains available because neither its value nor its proof hypotheses have changed. In particular `Z_old>=S^2/[8sqrt(DB)(c+S)]` still uses the original matching loads and original degree cutoff. Substituting the sharper factor does not authorize spending part of that same surplus again without recording a reduction.

For (11), use `alpha lambda<=lambda` and `1-alpha<=q/d` term by term. These are upper bounds on the single new exception. Weighted Cauchy gives

    (sum_v ell_v lambda_v/sqrt(d_v))^2
       <=(sum_v ell_v/d_v)(sum_v ell_v lambda_v^2).

The square of each actual reciprocal hub average is at most the average of the squared reciprocals. Consequently the last factor is at most the stated `Q_H`, including zero-cross vertices via their zero average. Dividing by four proves (12). No loaded minimum-degree lower bound or unproved relation between hub degree and `F` occurs.

## Sharp-family calculation and exact restrictions

For even `t>=2`, the original core degrees are `t+1`, hub degrees are `t^3`, and `B=t^2,D=t+1` satisfy `1<=D<B`. Each core vertex has `c_v=t,q_v=1`, the stated `alpha_v`, and `lambda_v=t^(-3/2)`. With the full feasible core matching, every internal edge has coefficient one, so `G_unused=Xi=0`. The exact identity gives `epsilon_new=Gamma+Z_old` there.

The auxiliary and original cross sums are `t^2` and `t^(5/2)/sqrt(t+1)`, respectively. Thus

    Gamma=t^2-t^(5/2)/sqrt(t+1)=t/2+O(1).

The source's exact old-exception formula is `t^2/[2sqrt(t+1)]`, asymptotic to `t^(3/2)/2`. Its exact surplus formula simplifies to `sqrt(t)/8+O(t^(-1/2))`. Hence `epsilon_new=t/2+O(sqrt(t))`. Since `U=t^3/[2(t+1)]`, the effective factor is asymptotic to `1/t`, while the old ratio is exactly `sqrt(t+1)/t`, of order `t^(-1/2)`.

The original graph has a perfect matching: match the `t` hubs to endpoints of `t/2` complete original core pairs, then retain all other core pairs. Its mass is `F=(t^3+t)/2`, attaining the order upper bound. Restriction to degrees at most `D` removes the selected hub-core matching edges. It leaves exactly `t` core vertices with zero load and all remaining core loads one.

Because every core vertex has identical original degrees and identical `chi_v`, each exception is multiplied by exactly `1-t^(-2)` relative to the full-core calculation. Its asymptotic scale is unchanged; `U` has that same factor, so the ratio `theta` is unchanged as well. The remainders `G_unused` and `Xi` need not stay zero after restriction, and the source does not claim they do. The exact identity remains valid with their actual nonnegative values.

It follows that the new exception has order `F^(1/3)` on this attributed family, while the old threshold exception has order `F^(1/2)`. These are family-specific statements, with the original-optimum restriction handled explicitly.

## Stopping example and verdict limits

In the final example, a hub adjacent to `u` and `m` leaves has degree `m+1`; after adding `uv`, the nonhub degrees are `d_u=2,d_v=1`. For `B=m>2,D=2`, the hub threshold and support conditions hold, and `lambda_u=1/sqrt(m+1)` approaches `1/sqrt(B)`, while `lambda_v=0`. This valid pointwise example prevents replacing actual reciprocal averages by an unproved stronger universal scale. It makes no aggregate near-leading claim.

The source correctly stops at the finite identity, effective matching factor, mixed-moment inequality, and sharp-family check. It supplies no uniform rate for the new moments or `theta`, no completed new restriction schedule, and no new universal remainder exponent. No correction is required for the exact artifact reviewed here.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "matching exception source audit b82265aa4c95e344ba7adc42d2d9ba67d76da4369866470b4f5ed9bde51fd229",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Same-surplus exact identity, unused coefficient positivity, zero cases, effective factor, mixed moments and original-optimum family restriction reconstructed."], "limits": []},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned review report written; no source or universal theorem changes."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Exact source and dependency hashes checked and all new finite algebra inspected symbolically."], "limits": ["No numerical, literature or compilation work."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current canonical guidance read; bounded symbolic-only no-delegation audit followed."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Unique review path; source, manuscript and other assigned notes untouched."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Exact-artifact verdict with replayable proof checks delivered for parent integration."], "limits": ["No core integration or publication in this assignment."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed proof or repair action arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Records why exact unused remainders preserve the old surplus and why full-core zero remainders must not be assumed after restriction."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical content and artifact identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Finite PASS and family-specific scales distinguished from unproved uniform rates, new exponents and novelty."], "limits": []}
  },
  "decision": "ready"
}
```
