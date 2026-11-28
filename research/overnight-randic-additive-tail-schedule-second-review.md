# Second independent audit: additive-exception four-ninths schedule

Reviewed 2026-11-28. Verdict: **PASS**, with no required mathematical correction, for `overnight-randic-additive-tail-schedule.md`, exact SHA-256:

    104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12

The complete continuation correctly applies the independently checked reciprocal-moment input, obtains a fixed lower-threshold graph partition from an old structural witness, initializes a separate matching restriction, controls every finite prefix, and proves the stated universal `O(F^(4/9))` remainder with an absolute constant. No correction to the exact source is required. This is an internal mathematical audit, not a novelty or external-refereeing claim.

## Scope, independence, and completed plan

1. Verify exact input identities and the application boundary of the new reciprocal-moment certificate.
2. Check the old witness's hypotheses, actual surplus, lower-threshold count, cross-volume preservation, and paired hub allowance.
3. Reconstruct the fresh seed, uniform positivity, weighted-tail bound, and cumulative-loss recurrence.
4. Check finite schedule sums, amplification, all-prefix bootstrap, actual final deficit, and the all-mass extension.
5. Recheck exact hashes and deliver only this second-review report with a validated receipt.

All checks pass. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seeds none. Only this assigned review is written. No mathematical scripts, numerical process, delegates, core/source edits, compilation, commits, publication, or novelty assessment were used. Hashing and receipt validation are metadata work. The project adapter is absent. The 20-minute budget is a bound, not a claimed duration.

This reviewer independently audited the new reciprocal-moment source `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`; its PASS review is `overnight-randic-reciprocal-moments-review.md`, SHA-256 `8b9ebc27e4a3161030e65fdeebbabd910ea4bc3a38231cb29f14f2a33453c8af`. The present review independently checks the new continuation and its full dependency application. Earlier accepted notes, including an old schedule previously authored by this reviewer, are inherited accepted dependencies; this report is not counted as a fresh independent audit of those older source notes themselves.

Exact older inputs read or directly rechecked for their used interfaces are:

- Old schedule: `17b1e74921b03af533c28e27f47737f2e20ab3d198b2911326a63f64ef32132f`.
- Joint incidence: `65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17`.
- Downward threshold: `beb32da75e23fc2ad51016a2e98c820977024bb273476bf8154f10ae2588da95`.
- Original hub payment: `6edc500d0c66d969cd213071c0a87b57c59f49e62186ded8e0295e6b4a2e39f8`.

## Old witness: every structural hypothesis holds before repartition

In the class `R<=K_*F^(2/3)`, `m<=18F^(4/3)`. At `F>=F_w=10^576`, the accepted old schedule supplies a restriction supported at `D_w=d_wF^(1/3)`, `d_w=10^48`, with total loss at most `117F^(5/6)`.

The old joint input at `B_0=MF^(2/3)`, `M=10^8`, requires `F>=M^30`, cutoff multiplier in `[1,F^(1/6)]`, and loss at most `F/M^2`. All hold: `F^(1/6)>=10^96`, which exceeds both `d_w` and `117M^2`; also `F_w>=M^30`. Thus its positive cross-volume lower bound `c_0>=F^(4/3)/12` is available, not assumed merely from the old hub count.

The old slack estimate gives exactly

    E_w<=[702+10sqrt(Md_w)]F^(1/2)=C_Ew F^(1/2).

The exact old cross-load debt then gives `K_0<=11664C_Ew F^(7/6)`. Its structural hub bound gives `h_0<=C_HF^(1/2)` after using `F^(1/3)<=F^(1/2)`. The accepted actual-surplus square gives `Z_0<=2E_w+4sqrt(Md_w)F^(1/2)`, proving the stated `C_Z`. This is an upper bound for the actual old surplus vertex sum, not merely for a lower envelope of it.

Choose the fixed `T` as in the source. The inequalities `T>=4C_H` and `T^(3/2)>=128C_Zsqrt(M)` imply separately

    C_H<=T/4,
    32C_Zsqrt(M/T)<=T/4.

Hence `H_*<=T/2`. The condition `F^(1/9)>=2T/M` ensures `B=TF^(5/9)<=B_0/2`. Also `T>=2d_w` and `F>=1` give `D_w<B`, while `T>=4C_H` gives `B>=2h_0` with room to spare. Therefore the downward-threshold lemma is applicable before invoking any new-threshold positivity.

It counts every new hub and gives

    h(B)<=C_HF^(1/2)+32C_Zsqrt(M/T)F^(5/9)
         <=H_*F^(5/9)<=B/2.

The old surplus is used to bound graph structure only. It is not transferred as additional positive credit to the new ledger.

## Cross-volume preservation and the paired allowance

Every old positively loaded vertex has original degree at most `D_w<B`, so it remains a nonhub at the new threshold. The new hub set contains the old one. For each such vertex its hub incidences can therefore only increase. Using its unchanged load at most one,

    c_new>=C_load,new>=C_load,old=c_0-K_0.

This accounts for old cross edges that become hub-internal: those removed nonhub endpoints have zero old load, and are not incorrectly retained in the loaded lower bound. The threshold `F^(1/6)>=24C_K` makes `K_0<=F^(4/3)/24`. Thus the new graph has

    F^(4/3)/24<=c<=18F^(4/3),

before using the positive-cross reciprocal certificate. This is a graph property fixed for the entire new schedule, independent of its matching choice.

Since `e(H)<=h(B)^2/2`, the actual original paired allowance satisfies

    P<=[h(B)^2]/[2sqrt(c)]
      <=sqrt(6)H_*^2F^(4/9)<=3H_*^2F^(4/9).

Its exponent and coefficient are correct. No quadratic-feedback small-branch assertion is used, and no uniform lower bound on `lambda_H` is needed: the later argument drops its nonnegative spectral debt rather than dividing by it.

## New finite input and uniform state conditions

The new schedule fixes this graph partition and restricts one new original optimum throughout. It may differ from the old structural witness. The new retained mass is never inferred from the old witness's restriction.

At a current cutoff `D=F^(1/3)s`, `1<=s<=F^(2/9)`, assume only the current `f>=F/2`. Used Cauchy and `U<=R` imply `tau>=F^(1/3)/6`, so

    r>=F^(1/3)/(288s)>=F^(1/9)/288.

The threshold `F^(1/9)>=9216` gives `r>=32` and `rho=8/r+1/4<=1/2`. Separately,

    eta=T^(-1/2)F^(-1/9)sqrt(s)<=T^(-1/2)<=1/8.

Thus `a=1-4eta>=1/2`, `beta=1-rho>=1/2`, and `D<B`. The previously proved cross-volume bound supplies `c>0`. These verify every hypothesis of the newly audited reciprocal certificate before its use.

Its slack is exactly the source's `E`, with leading retained term `K_*f^(2/3)`, full surplus completion cost `2sqrt(DB)/beta`, and paired allowance `P`. The simultaneous debt is

    E>=a g+2f^2(J+K)/Y^2
                    +lambda_H g_sp/(2sqrt(c))>=0.

The graph's `R_HH` is paid once through `P`, and the new surplus has already been reduced by its declared `rho` expenditure. No old slack definition or old gap coefficient is substituted.

## Additive costs and tail compatibility

The additive exception satisfies

    epsilon_0<=432sF^(1/3)
        +4(288s)^(3/2)T^(-1/2)F^(2/9).

After division by `F^(4/9)sqrt(s)`, the two variable factors are `sqrt(s)F^(-1/9)` and `sF^(-2/9)`, both at most one on the entire cutoff range. The completion cost is at most `4sqrt(T)F^(4/9)sqrt(s)`, and `P` is bounded by `3H_*^2` times that scale because `s>=1`. Consequently the source's `C_E` bounds all three costs.

The elementary product-loss bound `K_*(F^(2/3)-f^(2/3))<=3ell F^(-1/3)` follows from `x^(2/3)>=x` on `[0,1]`. It gives the exact stated coarse slack estimate

    0<=E<=3ell F^(-1/3)+C_EF^(4/9)sqrt(s).

For the new tail, `a<=1` permits the relaxation `E>=a[g+2f^2J/Y^2]`. The exact matching identities and the usual high-endpoint split give removed retained mass at most

    16[J+tau^2g]/M_next
       <=12EY^2/[a f^2M_next].

Here `T_m<=Y/2`, so `tau^2<=Y^2/(4f^2)`. This proves compatibility using the new debt rather than assuming the old tail coefficient survived. With `Y<=54F^(4/3)`, `f>=F/2`, and `a>=1/2`, the prefactor is at most `279936F^(2/3)`. Also `T_m<=m` gives `tau<=36F^(1/3)`, so every next multiplier at least 288 satisfies `M_next>=8tau`.

## Fresh seed, recurrence, and finite induction

Restricting the new original optimum directly at `D_0=F^(5/9)` removes at most `2m/D_0<=36F^(7/9)` mass. This seed is mathematically separate from the old natural-cutoff witness, whose larger loss is not restored or renamed.

Multiplying the current slack estimate by the tail prefactor and dividing by `M_next=F^(1/3)s_next` gives exactly

    additional loss<=839808ell/s_next
       +279936C_EF^(7/9)sqrt(s)/s_next.

The fixed choice `G=10^6(1+C_E)` exceeds both coefficients. Adding all previous loss and normalizing by `F^(7/9)` proves the stated recurrence. No loss term is reset.

With `A=G^4` and `F>=A^9`, the starting multiplier `s_0=F^(2/9)>=A^2`. Repeated two-thirds powers terminate in `(A,A^(3/2)]`, after which the final cutoff `A` decreases the multiplier again. Every state stays inside the required cutoff range, and every next multiplier exceeds 288.

For intermediate steps `sqrt(s)/s_next=s_next^(-1/4)`. Reverse endpoints have exponents `(3/2)^j>=1+j/2`, yielding the geometric bounds `1/(A-sqrt(A))` and `1/(G-sqrt(G))`. The appended step contributes `1/A` and at most `1/G`. Thus the sums and every prefix obey the source's `<3/A` and forcing `<3` bounds. Amplification is below `exp(3/G^3)<3`, giving every valid finite prefix loss below `117F^(7/9)`.

This estimate closes the current-mass bootstrap: initialization has `f>=F/2`, each valid step permits the recurrence, and its prefix estimate gives the condition for the next step because `F^(2/9)>=A^2>234`. The terminal application is justified by the same induction. No final retained state is assumed in order to validate an earlier one.

## Actual deficit and all masses

The final conclusion comes from rearranging the exact slack, retaining `-E`, and only then dropping it using nonnegativity. At `s=A`, the total loss term is at most `351F^(4/9)` and the additive graph/exception/completion costs are at most `C_Esqrt(A)F^(4/9)`. This proves (12) directly for the actual deficit, rather than inferring it from an upper bound on slack alone.

The single threshold

    max{F_w,1,A^9,(2T/M)^9,(24C_K)^6,9216^9}

contains all old-witness, repartition, cross-volume, positivity, range, and prefix requirements checked above. Every constituent is fixed and finite; none depends on the graph or schedule length. Choosing any one fixed `T` satisfying its displayed finite lower bounds therefore gives an absolute threshold and an absolute final coefficient.

For smaller positive `F`, the ratio of the leading term to `F^(4/9)` is `K_*F^(2/9)<3F_*^(2/9)`. The source's added constant covers that interval with `R>=0`. The above-leading class is immediate, and `F=0` is immediate. This establishes the all-graph quantifiers of the candidate theorem once its exact accepted inputs are used.

The proof does not show optimality of the exponent, a universal one-third correction, practical constants, historical novelty, or external human acceptance. Any change to the reviewed source or its relied-upon exact finite inputs needs renewed evaluation.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "second additive tail schedule audit 104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Old structural witness, cross-volume preservation, new reciprocal input application, fresh seed, exact tail, finite prefix induction and actual all-mass deficit reconstructed."], "limits": []},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned second review written; independent new continuation audit separated from inherited older source acceptance."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Exact schedule/input hashes checked; new reciprocal input independently audited by this reviewer; all new finite proof interfaces checked symbolically."], "limits": ["No numerical, literature or compilation work."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current canonical guidance read and bounded symbolic-only no-delegation assignment followed."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Unique second-review path; source, manuscript and core untouched."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Exact-source PASS and full-chain finite verification delivered for parent integration."], "limits": ["No publication or manuscript integration in this assignment."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed proof or repair action arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Records why the old witness supplies graph structure while a separate original optimum supplies the smaller cumulative loss, and why the new gap coefficient must be preserved."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical content and artifact identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Exact conditional proof acceptance distinguished from optimality, novelty, compilation and external refereeing."], "limits": []}
  },
  "decision": "ready"
}
```
