# What remains between the polylogarithmic correction and the one-third endpoint

Written 2026-11-28. **Bounded symbolic exploration, not an endpoint theorem.** This note checks whether summable losses of the reserved cross index remove the remaining loss in the strict-slack polylogarithmic argument. They remove its declining cross coefficient and permit uniformly bounded regenerated core constants. They do not remove the preliminary cutoff loss in the current proof.

The main frozen dependency is `overnight-randic-slack-interface-exploration.md`, SHA-256 `d2b8109892e606bc2f4cec5809b6693340225f14d43417dfe9607e17cfa4d750`. Its exact-source independent review `overnight-randic-slack-interface-review.md`, SHA-256 `8a216dc9813c058d94a3526cb3f7633aecd69323bd1da415f1ec3e1e7890fb8a`, reports PASS. This note neither changes that source nor supplies an independent audit of its author's own earlier work. The earlier local boundary note is `overnight-randic-endpoint-next-obstruction.md`, SHA-256 `c6e7a221f44aadf68f4cfeb790484a3083b659642395132c7c9d3b39f32eaaf8`. Its old raw hub-constant feedback obstruction does not apply to the strict-slack interface, which removes the premise that the new hub multiplier must dominate the old hub coefficient.

The accepted finite inputs used through the frozen source are the reciprocal certificate `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`, its independent audit `8b9ebc27e4a3161030e65fdeebbabd910ea4bc3a38231cb29f14f2a33453c8af`, reserved all-hub estimate `ab40e0ae5dc7538376adb05aceb1dd27e9e260ba9d3406f43258fd902520ce1d`, its independent audit `2d706334aa8608d5d0a8266f4261729883534e27080d3503c1f44baf7b58223b`, four-ninths schedule `104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12`, and finite outer framework `dcdd21484a71d04bb85c956bb7cd7c978dd55a5ed8fe40f9f60d11d01bb1284d` with audit `d2f5349b3343210d3619b38c3ad1a1650cd29bc2805bbb9232e7e9d27410dc15`. This is a modification of two explicitly identified parts of that chain, not a separate proof from first principles.

## 1. Summable cross loss is possible

Use the frozen source's notation. The old exponent is `delta=delta_j=(3/4)^j/9`, the new one is `d=3delta/4`, and the adaptive partition ranges over

    F^(1/3)<=D<=F^(2/3-d),
    B(D)=max(64D,64F^(1/3+2d)),
    B_max=128F^(2/3-d).

Its exact transfer inequality is

    c(B(D))>=c_old-K_old-h_old B_max,
    K_old<=k_j F^(1+delta),
    h_old<=h_j F^(1/3+delta).

Instead of spending half the old lower coefficient each round, define before all rounds

    epsilon_j=c_0/2^(j+2), c_0=1/24,
    c_j=c_0-sum_(i<j) epsilon_i.

The finite gates

    F^(1/3-delta)>=2k_j/epsilon_j,
    F^(1/3-delta+d)>=256h_j/epsilon_j             (A)

give respectively `K_old<=epsilon_j F^(4/3)/2` and `h_old B_max<=epsilon_j F^(4/3)/2`. Consequently

    c(B(D))>=c_(j+1) F^(4/3),
    c_(j+1)=c_j-epsilon_j>=c_0/2>0.              (B)

Both denominators of the exponents in (A) are positive: `1/3-delta>=2/9` and `1/3-delta+d>=11/36`. In particular every finite round can enforce these gates. This uses the same original-degree loaded-incidence transfer as the frozen source, including thresholds above the old partition threshold. It does not assume monotonicity in the direction that loses old hub rows.

## 2. Regenerated core coefficients can then be bounded uniformly

Put `c_min=c_0/2`. In every new certificate, safely weaken (B) to `c>=c_min F^(4/3)`. The strict-slack count bound remains `h(B_low)<=2F^(1/3+2d)` with `B_low=64F^(1/3+2d)`. Therefore its hub payment, and the constants defined in the frozen source, satisfy

    P_hub<=2/sqrt(c_min) F^(4d),
    C_E=C_D+32+2/sqrt(c_min),
    C_D=464+288^(3/2)/2,
    J_*=279936C_E, G=10^6(1+C_E), A=G^4,
    L_pre=3(36+J_*), L_final=3(L_pre+3),
    C_new=3L_final+C_Esqrt(A),
    C_rest<=1+11664/sqrt(c_min)+4sqrt(2).

These are now fixed constants. The new support multiplier A, threshold multiplier 64, unloaded-defect coefficient `5832C_new`, surplus coefficient `4C_new+128sqrt(A)`, and hub coefficient `A+2C_rest C_new` are fixed as well. Choose one finite constant `B_*` that bounds these and the initial interface coefficients. Every regenerated core coefficient is then at most `B_*`. This is valid because old support, hub and surplus coefficients enter only finite strict-slack gates; they are not fed back into these formulas. Each outer step still starts a fresh restriction of the original optimum, and all losses inside that restriction are cumulative.

The two new cross gates have logarithmic right sides `O(j+1)` solely because `epsilon_j^(-1)=2^(j+2)/c_0`; their powers stay bounded away from zero. Multiplying their logarithmic F thresholds by d gives `O(d(j+1))`, uniformly bounded in j. All normalization, count, reciprocal-rho, late-A, mass and lambda gates have fixed right sides under the uniform core bound, so their d-normalized logarithmic thresholds are uniformly bounded too. The inherited threshold contracts by 3/4 when so normalized.

There is one exception in this existing proof: the preliminary step-count gates.

## 3. The current preliminary gates still prevent the endpoint deduction

The source's preliminary half-drop ladder has

    N=ceil(2/(3d)-6),
    F^(d/2)>=N,
    F^(2d)>=839808N.                             (C)

Thus `N` tends to infinity as d tends to zero and the first gate forces

    d log F>=2 log N.

Even though the core deficit coefficient is now uniformly bounded, this argument certifies a deficit of order `F^(1/3) F^d` only when its multiplier `F^d` is at least `N^2`. The multiplier cannot be kept bounded while the round index tends to infinity using (C). For bounded round index d is fixed positive, which also does not give a uniform one-third remainder over unbounded F. Repairing cross-coefficient decay alone therefore does not prove `R>=K_*F^(2/3)-C F^(1/3)`.

This is a limitation of these sufficient gates and their derivation. It does not show that the theorem is false or that every possible proof needs a logarithmic factor.

## 4. Moving the preliminary cutoffs alone does not fix the existing positive-cost budget

There is a stronger local obstruction to merely rescheduling the same componentwise cost estimate. Consider any finite strictly decreasing preliminary cutoffs

    D_0=F^(2/3-d)>D_1>...>D_N=F^(1/3+2d),

for `F>1`, `0<d<=1/12`. At each current cutoff the source bounds the positive certificate cost by an expression containing `C_D D_i`; its tail coefficient is `279936F^(2/3)/D_(i+1)`. In the standard recurrence obtained by substituting that entire upper allowance, the corresponding positive forcing term is

    279936 C_D F^(2/3) D_i/D_(i+1).

After normalizing mass loss by `F^(2/3+d)`, put `J_D=279936 C_D`. The unrolled componentwise allowance contains at least

    J_D F^(-d) sum_(i=0)^(N-1) D_i/D_(i+1),     (D)

because its other recurrence coefficients and terms are nonnegative and each amplification factor is at least one. For `r_i=D_i/D_(i+1)>1`, the elementary inequality `r_i>=log r_i` gives

    sum r_i>=sum log r_i=log(D_0/D_N)
             =(1/3-3d)log F.

Consequently this particular certificate budget is at least

    J_D F^(-d)(1/3-3d)log F.                    (E)

Suppose d tends to zero and `d log F<=K` for a fixed K, as a bounded `F^d` endpoint deduction using a fixed core coefficient would require. Then F tends to infinity in any such sequence relevant to unbounded masses, and eventually `(1/3-3d)>=1/6` and `F^(-d)>=exp(-K)`. The budget (E) therefore diverges at least as `(J_D/6)exp(-K)log F`, irrespective of the number and positions of the intermediate cutoffs.

The direction of this statement matters. **It is a lower bound on the upper-bound allowance produced by the unmodified componentwise recurrence. It is not a lower bound on actual removed matching mass, actual E, the graph deficit, or any mathematical optimum.** The estimate `E<=...+C_DD+...` does not imply `E>=C_DD`. Cancellation, a sharper E estimate, or shared accounting could make actual losses much smaller. Only the proposed shortcut of retaining this full positive component allowance and optimizing cutoff positions is ruled out.

## 5. Concrete next proof boundary

A one-third endpoint continuation needs a new argument at the large-D preliminary stage. Possible mathematical targets are to reduce the additive reciprocal-exception cost `C_DD`, couple those payments across successive restrictions instead of paying them independently, retain useful negative slack so that a telescoping budget replaces (D), or start with a different matching restriction that bypasses the preliminary cutoff range. This note proves none of those targets feasible. It identifies exactly why bounded cross/core constants plus a different finite cutoff schedule are insufficient within the present ledger.

The reviewed polylogarithmic result is unaffected. This exploration does not prove a necessity result, improve its logarithmic power, settle historical novelty, or certify the true endpoint. Any new global consequence of the summable-loss modification requires a complete finite threshold selection and independent exact-source audit before promotion.

## Scope and timing

Only this assigned note was written. No numerical processes, mathematical computation scripts, literature queries, delegates, frozen-source/manuscript/shared edits, compilation, contacts, commits or publication were used. Explicit UTC samples during this task were 14:52:32 (from the continued task record) and 14:53:47 (live after continuation); work began before the first sample, so a total elapsed duration is not claimed. The assigned hard stop is 15:15Z. The final live observed time is recorded in the handoff.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "summable cross losses and the remaining preliminary positive-cost boundary",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["Exact summable cross-loss gates and uniform core constants derived; schedule-independent obstruction proved only for the declared positive upper-bound budget."],"limits":["Local author analysis; no independently audited endpoint or new global theorem."]},
    "scope_discipline": {"status":"pass","evidence":["Only assigned endpoint-boundary note written; frozen polylog source unchanged."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Source hashes, explicit epsilon schedule, finite gates and elementary ratio-sum proof supplied."],"limits":["No literature or new graph experiments."]},
    "policy_compliance": {"status":"pass","evidence":["Bounded symbolic task; no forbidden numerics, queries, delegates or shared edits."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Single assigned output boundary respected; parent informed that source remains frozen."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Local summability result and precise remaining obstruction delivered with dependencies and limitations."],"limits":["Independent acceptance and any global integration belong to lead."]},
    "recovery_quality": {"status":"not_exercised","evidence":[],"limits":["No failed operation or recovery arose."]},
    "learning_quality": {"status":"pass","evidence":["Obsolete raw hub-feedback objection retired; current limitation traced to preliminary positive component costs rather than declining cross coefficient."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Mathematical content and artifact hashes only."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["Explicitly distinguishes a divergent proof allowance from any actual graph lower bound and does not claim endpoint or novelty."],"limits":[]}
  },
  "decision": "ready"
}
```
