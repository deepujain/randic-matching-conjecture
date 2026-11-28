# Independent review of summable cross loss and the remaining proof allowance

Written 2026-11-28. **PASS for the stated finite summable-cross modification and scoped proof-allowance barrier; no required correction.** Exact reviewed source `overnight-randic-polylog-endpoint-boundary.md` SHA-256:

    0502dc4dbc8f4eb8f6f5989a46387d8596f08baf0cc220fabbc06967e102bcb8

The note correctly proves that summable cross-coefficient losses permit uniformly bounded regenerated core coefficients, while the declared preliminary positive-cost budget still cannot supply a bounded one-third correction merely by moving cutoffs. It does not prove any lower bound on actual graph deficit, actual removed mass or actual slack; in particular it proves no necessity of a logarithmic loss for graphs.

## Contract and evidence

Only this assigned review was written for the boundary task. Separately, the expressly assigned final-format addendum was appended to this reviewer's existing polylog manuscript review; no manuscript or mathematical source was edited. Numerical/search diagnostic time **0 seconds**, literature queries **0**, seed none. No numerical or mathematical computation scripts, searches, delegates, compilation, commits, publication or contact. Text/hash comparison and receipt validation were metadata checks only.

The stable boundary source was directly read and hash-checked. Its frozen strict-slack dependency is `overnight-randic-slack-interface-exploration.md`, SHA-256 `d2b8109892e606bc2f4cec5809b6693340225f14d43417dfe9607e17cfa4d750`, independently reconstructed in this reviewer's separate full-chain audit at SHA-256 `8a216dc9813c058d94a3526cb3f7633aecd69323bd1da415f1ec3e1e7890fb8a`. The local preliminary note is `c6e7a221f44aadf68f4cfeb790484a3083b659642395132c7c9d3b39f32eaaf8`. This review does not accept the boundary author's progress or self-review as proof.

Plan completed: check exact cross-transfer constants and summability; reconstruct the claimed uniform core coefficients and local gates; inspect the preliminary-count obstruction; derive the cutoff-ratio allowance bound with its direction explicit; separate that allowance from actual graph quantities and any unproved endpoint.

## 1. Finite summable cross-loss gates are correct

The frozen transfer inequality concerns actual old loaded incidences:

    c_new>=c_old-K_old-h_old B_max,
    B_max=128F^(2/3-d).

The prescribed losses `epsilon_j=c_0/2^(j+2)` have total sum c_0/2. In fact

    c_j=c_0-sum_(i<j)epsilon_i
       =c_0/2+c_0/2^(j+1),

so every finite c_j remains above c_min=c_0/2. The new coefficient c_(j+1)=c_j-epsilon_j is therefore valid and positive.

The first gate in (A) gives exactly `K_old<=epsilon_j F^(4/3)/2`. The other term is at most `128h_jF^(1+delta-d)`; the second gate, with 256h_j/epsilon_j, gives exactly its corresponding half-epsilon allowance. Thus their combined subtraction is at most epsilon_jF^(4/3), yielding (B). The powers satisfy `1/3-delta>=2/9` and `1/3-delta+d=1/3-delta/4>=11/36`. Both are positive and bounded away from zero.

This is a finite threshold modification of the original loaded-incidence transfer, including adaptive B above the old threshold. It does not assume that cross volume itself is monotone when hub rows are removed. All other strict-slack graph gates remain in force. The count and support coefficient gates still prove the old-load nonhub property and the h/B gate before a current paid certificate.

## 2. Uniform regenerated core constants follow, with local scope

Using the weaker fixed coefficient c_min in each new graph allowance and current certificate is legitimate because actual current c is at least c_(j+1)F^(4/3)>=c_minF^(4/3). The strict-slack count remains h<=2F^(1/3+2d). Hence the note's hub allowance, C_E,J_*,G,A,L_pre,L_final,C_new and general C_rest can all be chosen as the displayed FIXED finite constants depending only on c_min and absolute coefficients.

The terminal completion scale is still 8sqrt(A)F^e, so the displayed fixed Z and K coefficients are correct. The all-hub coefficient remains `A+2C_rest C_new`, after the same prior lambda gate. Old h,z,t and support constants enter only the explicit finite gates and do not reenter those core formulas. Choosing B_* to dominate the initial and regenerated coefficients proves the claimed uniform core bound. Every fresh outer matching sequence still counts its full original loss; no previously removed matching weight is recovered inside a sequence.

The two modified cross right-side logarithms grow at most linearly in j because epsilon_j^(-1) is proportional to 2^j and core coefficients are bounded. Their threshold exponents stay bounded away from zero. Their d-normalized logarithms are therefore O(d(j+1)), uniformly bounded along d=(3/4)^(j+1)/9. This is a statement about explicit finite gates, not an unproved graph rate.

All count, order, support, reciprocal, late-A, mass and lambda right sides may be bounded by fixed constants; their normalized exponent ratios are bounded, as in the frozen proof. The inherited normalized threshold contracts by 3/4. The exception is exactly the preliminary step-count gates, whose right side N grows with 1/d. The source correctly leaves any new global quantitative theorem or complete threshold selection outside its claim.

## 3. Existing step-count gates do not yield the endpoint

The preliminary count `N=ceil(2/(3d)-6)` diverges as d tends to zero. The first sufficient gate `F^(d/2)>=N` forces F^d>=N^2. Thus one cannot keep F^d bounded while sending the round index to infinity under these gates. Keeping the round index bounded leaves a fixed positive d, whose factor F^d is unbounded as F grows.

This excludes an endpoint deduction from the stated certificate expressions with the existing gates. It is not a lower bound on actual deficit, and the source does not say otherwise. Uniformity of an upper coefficient alone does not turn the still positive exponent d into zero.

## 4. Arbitrary rescheduling of the declared positive allowance

For any finite decreasing ladder between the specified endpoints, every ratio `r_i=D_i/D_(i+1)` exceeds one. Substituting the FULL positive C_DD_i part of the current E upper estimate into the current tail upper estimate gives the allowance term

    J_D F^(2/3) r_i, J_D=279936C_D>0.

Normalize by F^(2/3+d). In the unrolled upper-bound recurrence each subsequent amplification factor is at least one and all other allowed terms are nonnegative. Therefore the constructed componentwise allowance contains at least

    J_DF^(-d) sum r_i.

This is a lower bound on that CONSTRUCTED UPPER ALLOWANCE, not a reversed consequence for actual mass from a tail inequality. The source makes this distinction explicit.

The elementary bound r_i>=log r_i gives

    sum r_i>=log product r_i
       =log(D_0/D_N)=(1/3-3d)log F.

The endpoint powers are correct: `(2/3-d)-(1/3+2d)=1/3-3d`, positive on 0<d<=1/12. Thus formula (E) follows for any such ladder, independently of the number or positions of its intermediate cutoffs. Restricting to ladders satisfying every tail hypothesis only narrows this set and does not invalidate the allowance lower bound.

For a putative bounded F^d regime with d log F<=K, d tending to zero and F tending to infinity, eventually `1/3-3d>=1/6` and `F^(-d)>=exp(-K)`. The declared allowance therefore diverges at least as `(J_D/6)exp(-K)log F`. This rules out the proposed shortcut of retaining the same full positive per-step C_DD_i budget and only moving cutoffs.

It does NOT establish E>=C_DD_i. It does NOT lower-bound actual removed matching weight, actual retained-mass loss, actual graph deficit or an optimum over other proof strategies. A sharper current bound, negative-slack cancellation, telescoping payment or different starting witness could bypass this particular allowance. The source explicitly acknowledges those possibilities without claiming they are feasible or solved.

## Verdict and boundaries

PASS for the exact source's finite modification and proof-allowance barrier. The summable cross loss is a valid local improvement; the allowance obstruction is correctly confined to the specified componentwise recurrence. No endpoint, logarithmic necessity for graphs, improved optimal power or priority conclusion follows. The reviewed polylog theorem remains unaffected, and no source or manuscript change is required by this audit.

Canonical live Warp Speed, engineering, playbook and quality contracts were reread for this invocation. The matching project adapter remains absent; no substitute was created. Applied principles: preserve inequality direction, identify the actual object being bounded, keep inherited hypotheses at each finite step and distinguish a proof-budget limitation from graph impossibility. Numerical/search time **0 seconds**, queries **0**.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "independent endpoint-boundary audit 0502dc4dbc8f4eb8f6f5989a46387d8596f08baf0cc220fabbc06967e102bcb8",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["Exact summable cross gates, uniform core constants, preliminary gate obstruction and arbitrary-cutoff positive-allowance lower bound independently reconstructed."],"limits":["Barrier concerns a declared proof allowance, not actual graph deficit or necessity of logarithmic loss."]},
    "scope_discipline": {"status":"pass","evidence":["Only owned boundary review and separately assigned owned manuscript-review addendum written; no mathematical source edited."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Exact boundary source hash checked; every coefficient and inequality direction tied to the frozen strict-slack proof."],"limits":["No global endpoint consequence or complete new threshold-selection theorem."]},
    "policy_compliance": {"status":"pass","evidence":["No numerics, queries, mathematical scripts, delegates, shared source edits, compilation, commits or publication."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Assigned review boundaries respected; frozen source and manuscript unchanged."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Exact-source verdict and explicit local/global scope boundaries delivered."],"limits":["Lead owns any new theorem or integration."]},
    "recovery_quality": {"status":"not_exercised","evidence":[],"limits":["No failed execution or required mathematical correction occurred."]},
    "learning_quality": {"status":"pass","evidence":["Summability removes cross-coefficient decay while the independent positive preliminary cost remains a distinct limitation of the present proof budget."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Mathematical content and exact artifact identifiers only."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["Finite local result, actual quantities, constructed upper allowance and unproved endpoint carefully separated."],"limits":[]}
  },
  "decision": "ready"
}
```
