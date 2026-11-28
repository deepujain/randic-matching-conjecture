# Independent audit: reserved cross-index all-hub count and threshold transfer

Reviewed 2026-11-28. **PASS**, with no required mathematical correction, for `overnight-randic-next-hub-scale.md`, exact SHA-256 `ab40e0ae5dc7538376adb05aceb1dd27e9e260ba9d3406f43258fd902520ce1d`.

This accepts the stated finite reserved-payment estimate, all-hub bound, mixed threshold-transfer count and old-surplus upper bound under their explicit hypotheses. The currently audited universal remainder remains four-ninths. The new structural estimates do not establish a further exponent, optimality or historical novelty.

## Inputs and audit scope

Directly read the exact candidate and its accepted input boundary: reciprocal-moment source `724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430`, weighted top-row source `f0c6a5fcd445ce2e5a35404754efbbd4eba8d1f11bdb0e01fa57fe7f81c4aadb`, and original hub-payment source `6edc500d0c66d969cd213071c0a87b57c59f49e62186ded8e0295e6b4a2e39f8`. My authorship of the reciprocal-moment source is not counted as its independent audit; its separate independent acceptance is already recorded in `overnight-randic-reciprocal-moments-review.md` at hash `8b9ebc27e4a3161030e65fdeebbabd910ea4bc3a38231cb29f14f2a33453c8af`. This review independently checks the new consequences and full payment constants.

## Reserved top-row contribution

For the k rows of greatest actual loaded incidence, the accepted weighted lemma gives `sum_out C_u<=g_sp`, with `k<=max(0,floor(D)-1)`. Consequently `Q_I=c-C_I=K+sum_out C_u` lies in `[0,K+g_sp]` exactly.

Weighted reciprocal Cauchy on the actual edge weights ell gives

    X_IL >= C_I^2 / sum_(u in I,v~u)ell_v sqrt(d_u c_v).

For positive C_I the denominator is positive. For zero C_I the claimed relaxed lower bound follows from nonnegativity. With the source's vectors x and y, this denominator is exactly `x^T M y`. The norm calculation is correct:

    ||x||^2<=c+2e,
    ||y||^2=sum ell_v^2 c_v<=c,
    ||M||<=sqrt(c).

Hence the denominator is at most `c sqrt(c+2e)`. Rewriting the quotient yields `lambda sqrt(c)(C_I/c)^2`. Its relaxation via `(1-t)^2>=1-2t` gives the correct factor two in the Q_I loss. Adding original `R_HH` and using `1-lambda<=e/c` gives

    X_IL+R_HH>=sqrt(c)-P-2Q_I/sqrt(c).

All hub degrees remain original. The index on rows outside I is entirely in `X_rest`; unloaded fractions of rows on I also remain there. The argument does not replace a partial loaded payment with a whole-row payment.

## Same-slack payment and constants

Insert that last inequality into the accepted precompletion ledger, retaining X_rest. The square completion uses exactly the already reduced coefficient `beta Z`, and its cost is exactly `2sqrt(DB)/beta`. Scalar minimization and `2T_m=Y-(J+K)` then give

    E>=a g+2f^2(J+K)/Y^2+X_rest-2Q_I/sqrt(c).

This is a valid second inequality for the same E. The separate accepted debt inequality also applies to the same retained matching and original partition. Thus `K<=EY^2/(2f^2)` and `g_sp<=2sqrt(c)E/lambda` can be substituted into an **upper bound** on X_rest, proving

    X_rest<=E[1+Y^2/(f^2sqrt(c))+4/lambda].

This neither retains K or the spectral gap as additional positive credit nor subtracts a credit twice. It simply combines simultaneous necessary inequalities for the same quantities. R_HH has been used once through P, and Z once with its stated coefficient beta. In particular the source preserves the full retained leading coefficient and introduces no new relative eta loss.

## Every original threshold hub is counted

Under `h<=B/2`, every hub has `a_u>B-h+1>=B/2>=h` and `d_u<=a_u+h<=2a_u`. Each adjacent column has `c_v<=h`. Therefore its entire modified row index is at least

    a_u/sqrt(d_u h)>=sqrt(a_u/(2h))
                       >=(1/2)sqrt(B/h).

Because `c>0`, h is positive and these denominators are legitimate. The `h-k` rows outside I are wholly in X_rest, so

    h-k<=2sqrt(h/B)X_rest<=sqrt(2) C_rest E.

For the source's explicit finite assumptions,

    Y^2/(f^2sqrt(c))<=11664sqrt(24),
    4/lambda<=4sqrt(2),

so `C_rest<60000`. The relaxed final count `h<=k+120000E<=D+120000E` is valid. All graph, lambda and matching hypotheses are stated rather than inferred from this same count, so no circular bootstrap occurs.

For the conditional terminal four-ninths consequence, the earlier schedule supplies `D=O(F^(1/3))`, `E=O(F^(4/9))`, `h=O(F^(5/9))` and `c>=F^(4/3)/24`. The additional `lambda>=1/sqrt(2)` required by the explicit constant follows for sufficiently large F: `h^2/c=O(F^(-2/9))`, and `2e<=h^2`, so eventually `2e<=c`. Thus the new lemma gives `h=O(F^(4/9))` at that terminal state. If this consequence is integrated into a finite theorem, the finite condition `h^2<=c` can be stated before applying the constant version. No further universal deficit exponent follows just from this intermediate hub-count improvement.

## Mixed K/Z transfer

At a lower threshold with `D_old<B_1<=B_0`, every newly admitted hub was an old nonhub and has old load zero. Its individual summand in `K_0=sum_(v in N_0)(1-ell_v)c_0(v)` is therefore exactly `c_0(v)`.

The new hubs with `c_0(v)>d_v/2` each spend more than `B_1/2` of that old K, giving their count at most `2K_0/B_1`. For the disjoint remaining class, `q_0(v)>=d_v/2` and the exact old surplus summand is at least `sqrt(d_v)/(32sqrt(B_0))`, hence greater than `sqrt(B_1)/(32sqrt(B_0))`. Summing distinct vertices gives their count at most `32Z_0sqrt(B_0/B_1)`.

Adding old hubs proves the claimed complete count

    h_1<=h_0+2K_0/B_1+32Z_0sqrt(B_0/B_1).

There is no assumption that `B_1>=2h_0` in either vertex-class charge. Conversely the conclusion does not itself assert `h_1<=B_1/2`; the source explicitly preserves that distinction. K and Z merely bound numbers of disjoint vertex classes and are not added as new positive terms in another paid ledger.

## Upper bound on the same surplus and remaining barrier

Before surplus completion, the accepted original ledger and paired hub payment imply

    E>=beta Z+2L/beta-S/sqrt(Y).

Here `f^2/T_m+sqrt(Y)>=K_*f^(2/3)` and other nonnegative debts have been dropped. Since `S/sqrt(Y)<=sqrt(8LZ)`, this yields exactly

    E>=(sqrt(beta Z)-sqrt(2L/beta))^2.

Taking square roots and using `(x+y)^2<=2x^2+2y^2` proves `Z<=2E/beta+4L/beta^2`. Thus `Z<=4E+16L` for `beta>=1/2` is correct. This is an upper bound on the same Z; it does not restore its already consumed rho fraction.

At a terminal four-ninths state, `K_0=O(F^(10/9))` follows from the unloaded debt because `E=O(F^(4/9))`, `Y=O(F^(4/3))`, and `f` is bounded below by a fixed fraction of F. The new Z upper bound gives `Z_0=O(F^(4/9))`, and the original threshold is `B_0=Theta(F^(5/9))`. The transfer powers are consequently exactly `4/9`, `10/9-b`, and `13/18-b/2` as stated. In particular below `b=5/9`, the K term divided by B has a positive exponent. Its bound does not certify a small hub ratio there. This is a limitation of these available bounds, not proof that the actual ratio is large and not a universal remainder obstruction.

## Work receipt

Only this owned review was written. Symbolic checking only: zero numerical/search diagnostic seconds, zero literature queries, no seeds, no mathematical computation scripts, no delegates, no source or manuscript edits, no compilation, commits or publication. Exact source and input hashes were checked before delivery. Current shared engineering and quality guidance applies; no graph-research adapter is available. Applied principles were exact payment accounting, all original rows and vertices included, and separation of intermediate improvement from a new theorem or novelty claim.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "next-hub-scale audit ab40e0ae5dc7538376adb05aceb1dd27e9e260ba9d3406f43258fd902520ce1d",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status":"pass","evidence":["Reserved weighted cross payment, full constants, simultaneous debt combination, all-row count, disjoint K/Z threshold transfer and old-surplus square reconstructed."],"limits":["Dependency acceptance distinguished from current application audit."]},
    "scope_discipline": {"status":"pass","evidence":["Only assigned exact-source review written."],"limits":[]},
    "evidence_strength": {"status":"pass","evidence":["Stable source hash and exact finite hypotheses retained; terminal lambda gate explicitly checked."],"limits":["No historical-priority search or new exponent."]},
    "policy_compliance": {"status":"pass","evidence":["No numerics, queries, delegates, shared edits or publication."],"limits":[]},
    "collision_avoidance": {"status":"pass","evidence":["Unique owned review; candidate and manuscript untouched."],"limits":[]},
    "delivery_completeness": {"status":"pass","evidence":["Exact-hash verdict and remaining K barrier delivered to integrator."],"limits":["No integration or publication in this assignment."]},
    "recovery_quality": {"status":"not_exercised","evidence":[],"limits":["No failed proof or repair action arose."]},
    "learning_quality": {"status":"pass","evidence":["Simultaneous constraints on one slack do not double-spend credit; lower-threshold K barrier remains after old hub improvement."],"limits":[]},
    "privacy_safety": {"status":"pass","evidence":["Mathematical content and artifact hashes only."],"limits":[]},
    "reporting_truthfulness": {"status":"pass","evidence":["Finite structural PASS separated from universal exponent improvement, graph impossibility and novelty."],"limits":[]}
  },
  "decision": "ready"
}
```
