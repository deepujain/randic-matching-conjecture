# Independent audit of the additive-exception finite schedule

Reviewed 2026-11-28. **PASS for the four-ninths schedule and its stated all-graph conclusion**, conditional on acceptance of its finite inputs. Exact source: `overnight-randic-additive-tail-schedule.md`, SHA-256 `104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12`.

This review checks the application and finite schedule independently of its author. I authored the reciprocal-moment dependency and therefore do not count this review as independent verification of that dependency. A separate reviewer independently accepted that exact dependency `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`; its report `overnight-randic-reciprocal-moments-review.md` has SHA-256 `8b9ebc27e4a3161030e65fdeebbabd910ea4bc3a38231cb29f14f2a33453c8af`, checked directly. The distinction is material to the audit chain.

No required mathematical correction was found. Four-ninths is established by the finite arguments in this source, rather than inferred from formal scaling. No novelty, optimality, external human peer review, or universal one-third remainder follows from this audit.

## 1. Independent old witness and graph partition

The old accepted half-remainder schedule uses exactly `M=10^8`, `d_w=10^48`, `F_w=10^576`. Its retained loss `117F^(5/6)` satisfies the old joint lemma's stronger requirement `ell_w<=F/M^2` throughout `F>=F_w`. Also `d_w<=F^(1/6)` and `F>=M^30`. Thus its old finite cross lower bound and joint slack estimates are applicable before they are used here.

From `E_w<=6ell_w F^(-1/3)+10sqrt(Md_w)F^(1/2)`, the source's `C_Ew=702+10sqrt(Md_w)` is sufficient. The exact unloaded debt has bound `K_0<=11664F^(2/3)E_w`, which gives the stated `C_K`. The old all-hub bound gives the stated `C_H` after `F^(1/3)<=F^(1/2)`. The actual old surplus upper bound gives the stated `C_Z` because its completion scale is `sqrt(Md_w)F^(1/2)`. These are estimates for actual graph quantities and a genuine old witness, not conclusions about the new matching's retained mass.

The multiplier requirements imply `C_H<=T/4` and `32C_Zsqrt(M/T)<=T/4`; therefore `H_*<=T/2`. In addition:

- `T>=2d_w` gives `D_w<B` for all `F>=1`.
- `F^(1/9)>=2T/M` gives `B<=B_0/2`.
- `T>=4C_H` and `F^(5/9)>=F^(1/2)` give `B>=2h_0`.

The old-surplus moderate-row charge consequently applies to **every** new hub. Its exponent is `1/2+(2/3-5/9)/2=5/9`, giving `h(B)<=H_*F^(5/9)<=B/2`. There is no omitted population between the thresholds.

The positive cross count is established using the old witness's loads. They remain on the new nonhub side because `D_w<B`. Their loaded hub incidences can only increase, so the new graph cross count satisfies `c>=c_0-K_0`. The condition `F^(1/6)>=24C_K` ensures this is at least `F^(4/3)/24`, positive before any reciprocal of c is used.

Using simplicity and dropping the nonnegative `R_HH` only in an upper bound gives `P<=h^2/(2sqrt(c))<=sqrt(6)H_*^2F^(4/9)`. The relaxed coefficient three is correct. The partition, c and P depend only on the original graph and this threshold. Their estimates remain valid when a different original optimum is used in the new restriction schedule. Old surplus is not then spent again in a new ledger.

## 2. All-prefix positivity and costs

For a current actual restriction with `f>=F/2`, used Cauchy and `U<=R<3F^(2/3)` give `tau>=F^(1/3)/6`. Therefore at `D=F^(1/3)s`,

    r>=F^(1/3)/(288s)>=F^(1/9)/288

on the entire proposed range `1<=s<=F^(2/9)`. The explicit finite threshold `F^(1/9)>=9216` gives `r>=32` and `rho=8/r+1/4<=1/2`. Meanwhile

    eta=T^(-1/2)F^(-1/9)sqrt(s)<=T^(-1/2)<=1/8.

Thus `D<B`, `a=1-4eta>=1/2`, and `rho<1` hold uniformly before use of the finite dependency. The independent graph argument already supplied `c>0`. In particular the schedule maintains a strictly positive new Cauchy-gap coefficient for its tail estimate; it does not divide by a possibly zero coefficient.

The two additive exception terms are bounded by

    432sF^(1/3),
    4(288s)^(3/2)T^(-1/2)F^(2/9).

After division by `F^(4/9)sqrt(s)`, their variable factors are respectively `sqrt(s)F^(-1/9)<=1` and `sF^(-2/9)<=1`. The reduced-surplus completion cost is at most `4sqrt(T)F^(4/9)sqrt(s)`. Combining these bounds with the fixed P cap and the genuine cumulative loss gives exactly the stated

    0<=E<=3ell F^(-1/3)+C_EF^(4/9)sqrt(s).

For completeness, the loss coefficient is sufficient: under `f>=F/2`, `K_*(F^(2/3)-f^(2/3))<=2ell F^(-1/3)`, so coefficient three is a relaxation. There is no old relative eta loss in the new leading coefficient.

## 3. Tail compatibility with the new slack

The new simultaneous debt implies `E>=a[g+2f^2J/Y^2]`, since the J coefficient in the source is at least that right side and `K>=0`. This is the precise debt form required by the accepted finite tail proof. Thus that proof can be applied with this actual E and a; no old slack definition is silently reused.

The constants are consistent:

    12Y^2/(a f^2)<=12*54^2*8 F^(2/3)
                  =279936F^(2/3),
    tau<=m/f<=36F^(1/3).

Here `T_m<=m` follows directly from weighted AM-GM and endpoint loads at most one. A next multiplier at least 288 therefore satisfies the tail condition `M_next>=8tau`. The resulting new removed mass is at most

    839808ell/s_next
       +279936C_EF^(7/9)sqrt(s)/s_next.

The coefficient `839808=3*279936` and the exponent `4/9+2/3-1/3=7/9` are correct. Both coefficients lie below the stated `G=10^6(1+C_E)`.

## 4. Fresh matching initialization and finite prefix induction

The seed cutoff `D_0=F^(5/9)` is below B because `T>=64`. Counting original high-degree vertices removes actual matching mass at most `2m/D_0<=36F^(7/9)`. This seed is formed directly from a fresh original optimum. It does not recover any lost mass from the old witness, and the proof needs no relation between those two optimum matchings.

After adding prior loss, the recurrence is correctly

    L_next<=(1+G/s_next)L+Gsqrt(s)/s_next,
    L=ell/F^(7/9).

The additive one in the multiplier preserves every prior removal. The recurrence never substitutes a bound on newly removed mass for total original loss.

Set `A=G^4`. The condition `F>=A^9` gives `s_0=F^(2/9)>=A^2`. Iterating `s -> s^(2/3)` while above `A^(3/2)` terminates at an intermediate value in `(A,A^(3/2)]`; appending A therefore decreases every cutoff. Every next multiplier is at least A, hence exceeds 288.

For intermediate steps `sqrt(s)/s_next=s_next^(-1/4)`. Reversing their order gives the valid geometric bounds

    sum_intermediate 1/s_next<=1/(A-sqrt(A)),
    sum_intermediate sqrt(s)/s_next<=1/(G-sqrt(G)).

The final step adds exactly `1/A` to the first sum and at most `1/G` to the second. For this very large G their relaxed totals are `<3/A` and, after multiplication by G, `<3`. Thus the full multiplicative amplification is `<exp(3G/A)<3`. Every finite valid prefix satisfies `L<3(36+3)=117`, uniformly in F and in the number of stages. No limit of constants indexed by stage count is taken.

The induction is noncircular. Initialization is valid since `F^(2/9)>=A^2>234`. Given `f>=F/2` before one step, the already established graph and uniform cutoff hypotheses validate the new debt and tail estimates. The recurrence then bounds the next total loss by `117F^(7/9)<F/2`. This validates `f>=F/2` before the next invocation. The terminal certificate is consequently justified as well.

## 5. Actual deficit and all-mass conclusion

The source rearranges the exact new slack, keeping `-E` until after verifying `E>=0`. At final `s=A`, the cumulative loss term is at most `351F^(4/9)` and all declared costs are at most `C_Esqrt(A)F^(4/9)`. Hence

    R>=K_*F^(2/3)-[351+C_Esqrt(A)]F^(4/9)

under the explicit finite threshold. This establishes four-ninths, rather than only seven-fifteenths. No separate projected quadratic inequality is used or needed.

The stated `F_*` includes every finite threshold identified above: old witness validity, `B<=B_0/2`, the unloaded-volume payment establishing positive c, uniform r/rho positivity, and the full finite schedule. It also implies the ancillary seed bootstrap. All constants are fixed and absolute, although extremely large.

For `0<F<F_*`, nonnegativity of R and `K_*<3` give the claimed extension using `3F_*^(2/9)` as an extra coefficient. This handles bounded matching mass without asserting bounded graph order or finiteness of the class. Graphs above the leading term and `F=0` are separately immediate. Thus the conditional theorem applies to every finite simple graph once its input acceptance gate is satisfied.

## Scope and receipt

This is an internal symbolic audit of a finite proof and its dependency application. It does not assess historical priority, practical constants, award significance, external human acceptance, or optimality of the exponent. It leaves the necessary known-family one-third correction separated from this four-ninths upper error guarantee.

Only this owned review was written. Numerical/search diagnostic usage zero seconds, literature queries zero, seeds none, no mathematical computation scripts, no delegates, no core/source or manuscript edits, no compilation, commits or publication. Source and relevant review hashes were read directly and checked at handoff. Metadata hashing and receipt validation are separate from numerical search. Canonical live guidance and current engineering/quality contracts were reread in this continuation; no graph-research project adapter is present. Applied principles: exact dependency boundaries, all-prefix finite validation, independent acceptance/rejection, and a replayable source-hash verdict.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "additive-tail schedule audit 104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["Old witness graph bounds, new positive coefficients, tail constants, cumulative-loss recurrence, uniform prefix induction and final all-mass inequality checked."],"limits":["Finite reciprocal input independently accepted by a separate reviewer; this report does not independently audit its own author's dependency."]},
    "scope_discipline": {"status":"pass","evidence":["Only assigned schedule review written."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Stable exact source and separate dependency-review hashes checked; full finite proof reconstructed."],"limits":["No historical-priority investigation."]},
    "policy_compliance": {"status":"pass","evidence":["Bounded symbolic-only task; no numerics, queries, delegates, source edits or publication."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Unique owned review; candidate source and independent dependency review untouched."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Exact-hash finite-theorem verdict delivered with acceptance boundary and limitations."],"limits":["Integration and public claims belong to parent."]},
    "recovery_quality": {"status":"not_exercised","evidence":[],"limits":["No failed proof or repair operation arose."]},
    "learning_quality": {"status":"pass","evidence":["Records independent graph witness versus fresh matching seed, positive new gap coefficient, and why all prior losses remain in the recurrence."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Mathematical content and artifact hashes only."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["Four-ninths finite theorem separated from novelty, optimality and external peer review."],"limits":[]}
  },
  "decision": "ready"
}
```
