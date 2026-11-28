# Second manuscript integration audit: direct rows and half-power remainder

Reviewed 2026-11-28. Verdict: **PASS**, with no required mathematical correction, for the changed Randić section and its abstract/theorem integration in `manuscript.tex`, exact SHA-256:

    565b63814b2c56cf634ab50f41a9dca8b5c3773b4de1595a508a162d5059b371

The direct-row source checked is `overnight-randic-direct-loaded-rows.md`, SHA-256 `9c459555ea3b28c82031cf80913cb55662fb0b68f15f79b3e4a0456b6eb12caf`; the finite schedule source is `overnight-randic-half-remainder.md`, SHA-256 `17b1e74921b03af533c28e27f47737f2e20ab3d198b2911326a63f64ef32132f`.

This is an audit of the manuscript integration, whose author is separate from this reviewer. This reviewer previously authored the schedule research note; this receipt must not be counted as an additional independent audit of that source note. The entire integrated finite argument was nevertheless reconstructed below rather than accepted from a source verdict.

## Scope and completed plan

1. Read the exact manuscript and changed boundary, preserving a read-only core boundary.
2. Reconstruct the paid surplus and exact cross-volume debt.
3. Check actual auxiliary degrees, all-row payment, and finite absorption.
4. Check the cumulative-loss schedule, its weaker mass induction, actual deficit, and extension to every mass.
5. Compare theorem and abstract, recheck source hashes, and deliver this report.

All checks pass. Only this assigned report is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seeds none. No mathematical scripts, delegates, core edits, compile, commit, publication, or novelty assessment were performed. The parent reports compilation separately; this symbolic verdict does not certify a render. The project adapter is absent. The harmonic proof is outside this audit and unchanged in the inspected manuscript diff.

## Paid ledger and quantitative debt

The definitions keep original graph degrees in `U,T,W,S_0` and retained matching support. The unused endpoint baseline minus the finer cross-inflation factor is exactly

    q_v/(2 sqrt(Bd_v))
      -q_v sqrt(c_v)/[sqrt(Bd_v)(sqrt(d_v)+sqrt(c_v))]
    =q_v^2/[2 sqrt(Bd_v)(sqrt(d_v)+sqrt(c_v))^2].

The matching exception is precisely the displayed `epsilon_0`, bounded by `eta U`. This proves `R>=A_0 U+kappa R_B+Z`, keeping `R_B` available before weakening it to `sqrt(c)`. At `c_v=0` the actual cross increase is zero and the displayed residual remains valid. Isolates are omitted from reciprocal sums.

Cauchy gives `S_0^2<=8L_0 ZW<=8L_0 ZY`, because `ell_v^2 d_v^(3/2)<=sqrt(D)ell_v d_v` on loaded vertices. With `t=S_0/sqrt(Y)`, the inequality `sqrt(Y)-sqrt(c)<=t` and square completion give the manuscript certificate. Here `Y>=2T>0`, even when `c=0`. Minimizing `2A_0 f^2/Y+kappa sqrt(Y)` gives exactly `K_* A_0^(1/3)kappa^(2/3)f^(2/3)`.

The newly retained defect is exact:

    Q_0=c-sum_v ell_v c_v>=0,
    W=S_0+sum_v ell_v c_v,
    2T=Y-(J+Q_0)>0.

Expansion of the reciprocal therefore pays both `J` and `Q_0` simultaneously, with coefficient `2A_0 f^2/Y^2`, after subtracting the same scalar minimum. There is no discarded cross-load debt and no second use of a separately spent surplus.

The tail identities remain exact: `sum z_e b_e=J` and `sum z_e(a_e-mu)^2/a_e=T^2g/f^2`. If an endpoint degree exceeds `M>=8mu`, the manuscript's two cases give either variance at least `M/16` or degree asymmetry greater than `M/2`. Charging total retained weight gives `16[J+T^2g/f^2]/M`; using `T<=Y/2` and the paid debts yields `12E_0Y^2/(A_0 f^2 M)`. This counts matching mass and does not replace it by edge count.

## Auxiliary degrees and payment for every hub

In `R_B`, the auxiliary hub degree is `a_u=d_N(u)` and the auxiliary nonhub degree is `c_v=d_H_0(v)`. For a positively loaded nonhub, `c_v<=d_v<=D`, using original support. Multiplying each cross contribution by its load at most one gives `R_B>=sum_u C_u/sqrt(a_u D)`.

The identities `C_u=sum_(v in N(u) intersect N)ell_v`, `k_u=a_u-C_u>=0`, and `sum_u k_u=Q_0` are correct for arbitrary partial loads. Since each threshold hub has `a_u>B-h+1>=B/2`,

    R_B>=h sqrt(B/(2D))-Q_0/sqrt(BD/2),
    h<=R_B sqrt(2D/B)+2Q_0/B.

An entirely unloaded row has `C_u=0,k_u=a_u`; it is paid in full through `Q_0`. No row is dropped. When `h=0` the conclusion is immediate. In this finite specialization, `c=0` forces `h=0`, because a hub would otherwise have positive cross degree greater than `B/2`.

## Finite constants and actual deficit

The hypotheses `F>=1`, `R<=K_*F^(2/3)`, `f>=F/2`, `1<=s<=F^(1/6)`, and `B=M_0F^(2/3)` suffice. The preliminary bounds are established before the row estimate: `m<=18F^(4/3)`, `delta<=36/M_0^2<1/2`, and `eta<=M_0^(-1/2)F^(-1/12)<1/2`.

With `Y<=54F^(4/3)`, `2A_0 f^2>=F^2/4` gives `Q_0<=11664F^(2/3)E_0`. Independently, the paid ledger gives `R_B<=R/kappa<=3sqrt(2)F^(2/3)`. Thus the all-row count gives

    h<=6F^(1/2)sqrt(s/M_0)+(23328/M_0)E_0.

The product-loss inequality follows from fractional powers increasing factors in `[0,1]` and `1-abc<=(1-a)+(1-b)+(1-c)`. Substitution produces exactly the feedback `69984/M_0^2`. The remaining coefficient is `3/sqrt(M_0)+2sqrt(M_0)+18/M_0^(3/2)<=5sqrt(M_0)`. Absorption gives the displayed `halfslack` with constants `6,10`.

Crucially, `halfdeficit` retains the exact `-E_0` when rearranging the slack definition. Substitution leaves coefficient `-(1-69984/M_0^2)<0`, so dropping it is legitimate and gives

    K_*F^(2/3)-R<=3ell F^(-1/3)
                            +5sqrt(M_0)F^(1/2)sqrt(s).

This is the correct direct deficit interface. The integration never assumes the older rectangle-based structural hub bound follows from the direct row count. The stronger old preliminary condition `ell<=F/M_0^2` is unnecessary here.

## Finite schedule and weaker bootstrap

The tail thresholds are established using current retained mass only: `T<=m`, `f>=F/2` imply `T/f<=36F^(1/3)`, while `A_0>=1/2` and `Y<=54F^(4/3)` give prefactor `279936F^(2/3)`. Every next multiplier at least `288` therefore satisfies `M>=8T/f`.

Substitution of `halfslack` gives additional loss at most

    1679616ell/s_next
      +2799360sqrt(M_0)F^(5/6)sqrt(s)/s_next.

Both fixed coefficients, including `sqrt(M_0)` in the second, are below `G_0=10^12`. Dividing by `F^(5/6)` and adding every previous loss yields the manuscript recurrence without resetting accumulated loss. Initialization is `ell_0<=36F^(5/6)`.

For `F>=A^12`, `s_0=F^(1/6)>=A^2`. Repeated two-thirds powers terminate in `(A,A^(3/2)]`; appending `A` decreases the cutoff. Reverse endpoints are powers `(3/2)^r` of the last intermediate endpoint. Since `(3/2)^r>=1+r/2`, the two finite sums are bounded by `1/(A-sqrt(A))` and `1/(G_0-sqrt(G_0))`. The appended step contributes `1/A` and at most `1/G_0`. Hence total inverse-cutoff sum is below `3/A`, total forcing below `3`, and amplification below `exp(3/G_0^3)<3`. Every valid prefix satisfies `ell<117F^(5/6)`.

This closes the weaker induction without circularity: initialization has `f>=F/2` since `F^(1/6)>=A^2>234`; the current condition permits one recurrence step; its prefix estimate proves `ell_next<F/2`. Every retained matching uses the same original optimum and original degrees. No final matching is assumed before its existence is proved.

At final `s=A`, the direct deficit estimate gives the exact constant `351+5sqrt(M_0 A)` multiplying `F^(1/2)`. For `0<F<A^12`, `K_*F^(1/6)<3A^2`; adding `3A^2` handles this interval via `R>=0`. The `F=0` case is immediate. Thus one absolute constant covers every finite simple graph. The threshold `A^12=10^576` is correct and is presented as coarse.

## Integration verdict and limits

The abstract and Theorem `quantR` both state the resulting universal half-power error with absolute constant. The earlier three-fifths theorem remains a valid weaker intermediate result; its sharp-family construction continues to establish optimality only of the leading coefficient. The text correctly keeps the universal one-third correction open and makes no new novelty claim. The diff contains no harmonic-proof change.

PASS applies only to the exact manuscript hash above. Native compilation was not repeated in this assignment. No core or source correction is required, and no claim about publication priority or external refereeing follows from this review.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "manuscript integration audit 565b63814b2c56cf634ab50f41a9dca8b5c3773b4de1595a508a162d5059b371",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Reconstructed the paid ledger, Q_0 debt, all-row count, finite constants, prefix induction, direct deficit and all-mass extension."], "limits": []},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned review report written; core and harmonic argument untouched."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Exact manuscript and dependency hashes checked; full changed section inspected symbolically."], "limits": ["No numerical, literature or compilation work; reviewer previously authored the schedule source, so this is not another independent audit of that note."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current shared guidance read and symbolic-only bounded assignment followed."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Unique second-review output; no source or integration mutations."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Exact-source verdict and detailed proof receipt delivered for parent integration."], "limits": ["No publication or compile certification in this assignment."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No repair or failed mathematical approach arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Records why the direct deficit and weaker current-stage mass bootstrap suffice together."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical content and artifact identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Integration verdict distinguished from source authorship independence, compilation and novelty."], "limits": []}
  },
  "decision": "ready"
}
```
