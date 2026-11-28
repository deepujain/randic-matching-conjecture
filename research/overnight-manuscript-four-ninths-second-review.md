# Second manuscript integration audit: four-ninths remainder

Reviewed 2026-11-28. Verdict: **PASS**, with no required mathematical correction, for the new subsection containing Theorem `fourR` and its abstract integration in `manuscript.tex`, exact SHA-256:

    003bdd9ed986f1773a1b1ec7ab706af45b37ac117e675413f0c8c5fd90d490f4

The proof is present in the manuscript body: it does not merely cite the research continuation. Its endpoint payment, aggregate exception, old structural witness, fresh matching restriction, finite prefix argument, and actual final deficit are mathematically consistent with the independently audited source chain.

## Scope and completed plan

1. Read the saved manuscript at the exact assigned hash, including the preceding definitions and finite half-power proof used by the new subsection.
2. Reconstruct the exact unused identity and the aggregate exception in the new notation.
3. Check the full-leading slack, body-derived old witness, new-hub accounting, positive cross volume, and paired allowance.
4. Verify the separate original optimum, seed, tail coefficient, finite schedule, every-prefix induction, final deficit, and all-mass extension.
5. Compare the abstract and theorem, recheck hashes, and deliver only this review with a validated receipt.

All checks pass. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seeds none. Only this assigned report is written. No mathematical scripts, numerical process, delegates, manuscript/core/source edits, compilation, commits, publication, or novelty assessment were used. Hashing and receipt validation are metadata work. Compilation was reported separately by the parent and is not independently certified here. The project adapter is absent. The 20-minute budget is a bound, not a claimed duration.

The accepted comparison sources remain exactly:

- Reciprocal moments: `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`.
- Additive-tail schedule: `104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12`.

This reviewer independently audited both new sources before this integration audit. The manuscript author and this reviewer are separate; earlier accepted dependencies, including an old schedule authored by this reviewer, are not being counted as new independent source audits here.

## Exact endpoint accounting and the new notation

The proof retains original degrees throughout the matching moments. At a nonisolated nonhub, `alpha_v` and `lambda_v` are the accepted actual-cross quantities. With `c_v=0`, both are explicitly zero and `chi_v=B^(-1/2)`. Thus no no-cross exception is omitted. A positively loaded vertex has an internal matching neighbor, so `q_v>=1` wherever the proof divides by `q_v`; zero-load vertices create no exception. Isolates are omitted under the preceding proof's convention.

The exact cross inflation is `q_v alpha_v lambda_v/(2sqrt(d_v))`. The displayed `Xi` is exactly the difference between actual unused endpoint weights and the threshold floor, with the correct one-half factor for double endpoint counting. Every term is nonnegative because internal endpoint degrees are at most `B` and `0<=z_e<=1`.

The identity `1-alpha_v=q_v/(sqrt(d_v)+sqrt(c_v))^2` proves that `Z` is precisely the earlier surplus, not a new independent credit. Substitution gives exactly the manuscript's local unused expression. Consequently the displayed equality for `R`, including the nonnegative `mathcal G` and `Xi`, is valid. Used coefficients, unused credit, and the hub-internal contribution are not spent twice.

The symbols `r_*` and `omega` correctly replace the source's auxiliary `r` and `rho`. Here `tau=T/f` is the current matching mean; it does not denote the new fixed hub-threshold multiplier `T_0`. The manuscript's `Q_0` is the source's exact unloaded cross defect `K`.

For an edge meeting `{d<=2r_*}`, support at the other endpoint gives `sqrt(d_ud_v)<=sqrt(2r_*D)=tau/2`. The exact matching-gap identity therefore pays its used index with factor four. Counting each bad edge once includes both endpoint exception shares and costs at most `4eta g`. For the high-degree, small-cross class, the stated `16ell_v/d_v<8/r_*` ratio follows from `q_v>d_v/2`. In the remaining class the actual cross index pays the alpha-lambda component with coefficient `1/(2r_*)`; high internal degree spends `Z_v/Q`, and low internal degree is bounded using the total load `2f`. These classes cover every loaded endpoint. Any redundant upper payment on a high endpoint of a bad edge is harmless and creates no missing factor.

Thus `addex` has exactly the accepted coefficients, including `omega Z`. The proof explicitly leaves only `(1-omega)Z` available.

## Full-leading slack and its paid hypotheses

For `c>0`, the degree-vector spectral estimate uses squared vector norms `c+2e_H` and `c`, yielding `X_tilde>=lambda_H c/sigma`. Since `sigma<=sqrt(c)` and `1-lambda_H<=e_H/c`, addition of the original `R_HH` gives the stated clipped allowance `sqrt(c)-P`. The proof needs only this weaker bound, so omission of the optional spectral-gap debt from the source is legitimate.

With `beta=1-omega>0`, setting `t=S_0/sqrt(Y)` in the earlier surplus estimate gives

    sqrt(c)+beta Z>=sqrt(Y)-t+beta t^2/(8sqrt(DB))
                     >=sqrt(Y)-2sqrt(DB)/beta.

The body retains the full completion cost, rather than reusing the old cost after spending surplus. Since `U-4eta g=f^2/T+(1-4eta)g`, the scalar matching term has coefficient one. Expanding the exact relation `2T=Y-(J+Q_0)>0` and subtracting the scalar minimum proves `addslack` as printed. Under `4eta<=1` both displayed debts are nonnegative. Later uses correctly strengthen this to `1-4eta>=1/2` before controlling tails.

The finite aggregate exception can allow zero cross volume, but the manuscript's paired hub allowance requires `c>0`. The later witness argument establishes that condition before the new schedule uses the full slack. It is not inferred circularly from that slack.

## The old witness bounds are derived in the paper

The preceding finite half-power schedule supplies an actual witness at the fixed multiplier `A` with loss at most `117F^(5/6)`, for all sufficiently large `F`. Its `halfslack` is `O(F^(1/2))`. The previously displayed exact debt then gives `Q_(0,w)=O(F^(7/6))`, and `loadedrows` gives `h_0=O(F^(1/2))`.

The actual old surplus also satisfies `Z_0<=2E_0+4kappa^2sqrt(D_wB_0)`. To check the body statement directly, retain the old inequalities `S_0/sqrt(Y_0)<=sqrt(8sqrt(D_wB_0)Z_0)` and scalar minimum. They give

    E_0>=[sqrt(Z_0)-kappa sqrt(2sqrt(D_wB_0))]^2,

which implies precisely the claimed upper bound by the elementary square inequality. This step does not need a pre-existing positive lower bound for `c_0`.

Now `Y_0>=2f_w^2/R>=F^(4/3)/6`, and `Y_0<=3m=O(F^(4/3))`. Combining the actual surplus bound with `sqrt(D_wB_0)=O(F^(1/2))` gives `S_0^2=O(F^(7/3))`. Thus `S_0=O(F^(7/6))=o(F^(4/3))` and `c_0=Y_0-S_0>=F^(4/3)/12` eventually. All constants depend only on fixed old parameters, so this is an absolute eventual threshold, not a hidden graph-dependent or growing-stage estimate.

Choosing fixed `T_0` sufficiently large makes `C_H+32C_Zsqrt(M_0/T_0)<=T_0/2`. The remaining threshold relations follow eventually from their positive powers of `F`. Each newly admitted hub lies in the old nonhub set, has at most `h_0` old hub neighbors, and hence has internal old degree exceeding half its original degree. Its exact old surplus summand pays the stated `sqrt(B)/(32sqrt(B_0))`. Summing distinct vertex terms includes every new hub and gives the body bound on `h`.

Old loaded vertices have original degree at most `D_w<B` and remain new nonhubs. Their incidences into the enlarged hub set can only increase. Hence `c>=c_0-Q_(0,w)>=F^(4/3)/24` for large `F`. This accounts for edges that become hub-internal rather than assuming the cross count itself is monotone. The resulting `P<=h^2/(2sqrt(c))<=3H_*^2F^(4/9)` is correct and is independent of the new matching.

## Fresh seed, uniform range, and all finite prefixes

The manuscript explicitly starts a fresh original optimum and restricts it by original degree throughout. The old witness supplies graph structure only; its mass is never inserted into the new retained state.

Under the current hypothesis `f>=F/2`, used Cauchy gives `tau>=F^(1/3)/6` and `r_*>=F^(1/9)/288` uniformly on `1<=s<=F^(2/9)`. The fixed choice `T_0>=64` gives `eta<=1/8`; a single absolute large-mass threshold gives `r_*>=32`, hence `omega<=1/2`, `beta>=1/2`, and `1-4eta>=1/2` throughout the whole range.

The two displayed exception terms divided by `F^(4/9)sqrt(s)` have variable factors `sqrt(s)F^(-1/9)` and `sF^(-2/9)`, both at most one. The same scale bounds `P` and the full completion cost. Thus one fixed `C_E` suffices uniformly over all steps.

The tail argument is valid with the new slack: if `a=1-4eta<=1`, then `E>=a[g+2f^2J/Y^2]`. Together with `T<=Y/2`, the existing endpoint split gives `12EY^2/(a f^2M_next)`. Since `a>=1/2`, `Y<=54F^(4/3)`, and `f>=F/2`, its prefactor remains at most `279936F^(2/3)`. Also `tau<=m/f<=36F^(1/3)`, so the next multiplier 288 suffices. The old slack definition has not been reused.

The fresh cutoff `D_0=F^(5/9)` loses at most `36F^(7/9)`. Adding all prior loss to the new tail bound produces exactly the two recurrence coefficients `839808` and `279936C_E`, both dominated by fixed `G>=10^6(1+C_E)`.

The paper's preceding geometric argument applies with `A_1=G^4`: reverse exponents `(3/2)^j` give the two printed sums, the appended final step contributes `1/A_1` and at most `1/G`, and amplification is below three. Thus every valid prefix has total loss below `117F^(7/9)`, uniformly in its finite length. Initialization satisfies `f>=F/2`; the valid-prefix estimate establishes that condition before each later use. The inequality follows already from `F>=A_1^9`, since `F^(2/9)>=A_1^2>234`. No terminal state is used to justify an earlier step.

## Actual deficit, all masses, and statement consistency

At the final multiplier `A_1`, the proof rearranges the exact definition of `E`, retains `-E`, and then drops it because it is nonpositive. The matching-loss term is at most `351F^(4/9)`, and the remaining costs are at most `C_Esqrt(A_1)F^(4/9)`. This bounds the actual deficit and is not inferred solely from an upper bound for slack.

All large-mass conditions in the body are absolute conditions fixed before the schedule, and their maximum is finite. Enlarging the coefficient covers the remaining bounded interval because the ratio `K_*F^(2/3)/F^(4/9)=K_*F^(2/9)` is bounded there. The above-leading class and `F=0` cases are immediate. No bound on graph order or enumeration is assumed.

Theorem `fourR` and the abstract both state the resulting universal four-ninths error with an absolute constant. The retained half-power theorem is a valid weaker intermediate result and supplies the structural witness. The one-third correction remains open; the text makes no new optimality or priority assertion.

No required mathematical correction was found for the exact saved manuscript. This PASS is limited to the new integration and its checked in-paper dependencies; compilation and publication state are separate.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "second manuscript four-ninths audit 003bdd9ed986f1773a1b1ec7ab706af45b37ac117e675413f0c8c5fd90d490f4",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Full in-paper endpoint identity, aggregate exception, reduced surplus, old witness, positive cross volume, fresh matching schedule, finite induction and final deficit reconstructed."], "limits": []},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned integration review written; manuscript and source files untouched."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Exact manuscript and accepted source hashes checked; mathematical body verified rather than relying only on source references."], "limits": ["No numerical, literature or independent compilation work."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current canonical guidance read and bounded symbolic-only no-delegation audit followed."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Unique second-review output; no shared edits."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Exact saved-source verdict and full integration checks delivered for parent use."], "limits": ["No publication or compile certification in this assignment."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed proof or repair action arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Records the body-derived c_0 proof, explicit surplus fraction, and separation between structural witness and new retained matching."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical content and source identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Integration PASS separated from old-source authorship, compilation, novelty, optimality and external refereeing."], "limits": []}
  },
  "decision": "ready"
}
```
