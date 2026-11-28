# A finite surplus bootstrap permits a lower hub threshold

Written 2026-11-28. **Candidate finite structural lemmas, pending independent exact-artifact audit.** No new remainder exponent is promoted.

At a larger threshold `B_0`, the paid slack bounds the **actual** unused surplus `Z_0`, not just a lower envelope for it. Every vertex newly admitted as a hub at a sufficiently large lower threshold has a definite contribution to that old surplus. This gives a finite accounting of all moderate-degree new hubs. At a controlled natural-cutoff retained state, it permits a lower threshold proportional to `F^(5/9)` with `h(B)/B<=1/2`.

The structural conclusion does not by itself improve a Randić remainder: the ledger at the lower threshold must be justified separately, and the old surplus cannot be spent twice or silently transferred between partitions.

## Scope, sources, plan, and actual work

Direct sources read and hash-checked:

- Accepted joint-incidence lemma, `overnight-randic-joint-incidence.md`: `65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17`.
- The one-half candidate under independent audit, `overnight-randic-half-remainder.md`: `17b1e74921b03af533c28e27f47737f2e20ab3d198b2911326a63f64ef32132f`.
- Earlier paid-tail and endpoint ledger, `overnight-randic-endpoint-remainder.md`: `93338550c5f69dcabc70ab5dbb3cc2f96564c875ea06e7804b088976f77f5cf4`.

Plan: extract an upper bound on old unused surplus from its exact paid slack; charge every new moderate-degree hub to its own old surplus summand; give finite sufficient conditions for a smaller threshold; specialize using an explicitly stated retained matching state; test the need for quantitative rather than qualitative hypotheses.

One bounded symbolic branch and one explicit obstruction family were analyzed. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, parameter search, source/core edit, publication, commit, compilation, contact, or delegation. Only this assigned note is written. The 25-minute budget is a bound, not a claimed duration. Parent integration remains separate; the project adapter is absent. No historical novelty or improved universal remainder is claimed.

## 1. The old paid slack bounds the actual unused surplus

At an original-degree threshold `B_0`, put

    H_0={d>B_0}, N_0=V minus H_0, h_0=|H_0|,
    c_0=e(H_0,N_0), delta_0=h_0/B_0<1,
    kappa_0=sqrt(1-delta_0), L_0=sqrt(D B_0).

Let a retained feasible restriction of one original optimal matching have mass `f>0`, supported on original degrees at most `1<=D<B_0`. Define `eta_0=sqrt(D/B_0)<1`, `A_0=1-eta_0`, and the usual quantities

    U=sum_e z_e/sqrt(d_ud_v), T=sum_e z_e sqrt(d_ud_v),
    S_0=sum_v ell_v d_N0(v), Y_0=c_0+S_0>0.

The exact unused-surplus quantity from the accepted ledger is

    Z_0=sum_(v in N_0:d_v>0)
      q_v^2/[2sqrt(B_0 d_v)(sqrt(d_v)+sqrt(c_v))^2],
    q_v=d_N0(v), c_v=d_H0(v).

It satisfies

    R>=A_0 U+kappa_0 sqrt(c_0)+Z_0,
    U>=2f^2/Y_0, S_0^2<=8L_0Z_0Y_0.               (1)

Let

    E_0=R+2kappa_0^2L_0
      -K_*A_0^(1/3)kappa_0^(2/3)f^(2/3),
    K_*=3/2^(1/3).

Scalar minimization gives `A_0 U+kappa_0 sqrt(Y_0)` at least the leading expression subtracted in `E_0`. Thus (1) and the exact identity for the square-root difference imply

    E_0>=Z_0+2kappa_0^2L_0
                         -kappa_0 S_0/sqrt(Y_0)
       >=Z_0+2kappa_0^2L_0-kappa_0sqrt(8L_0Z_0)
        =[sqrt(Z_0)-kappa_0sqrt(2L_0)]^2.           (2)

Consequently

    Z_0<=[sqrt(E_0)+kappa_0sqrt(2L_0)]^2
       <=2E_0+4kappa_0^2L_0=: Z_bar.              (3)

This is an upper bound for the actual original-ledger surplus. It holds also when `c_0=0`, and uses no rectangle approximation or qualitative limiting rate. The expression in (2) is another retained square, rather than a proposed reduction of the exhausted scalar payment.

## 2. Charge every newly admitted moderate-degree hub

Fix a lower threshold with

    D<B_1<=B_0, B_1>=2h_0.                         (4)

Let `H_1={d>B_1}`, `h_1=|H_1|`, and `M=H_1 minus H_0`. Every new hub `v in M` was in `N_0` and has original degree `d_v>B_1`. It has at most `h_0` old hub neighbors. Therefore

    q_v=d_v-c_v>=d_v-h_0>d_v/2.

The pointwise lower bound for its old surplus summand is

    Z_(0,v)>=q_v^2/[8sqrt(B_0)d_v^(3/2)]
             >sqrt(d_v)/[32sqrt(B_0)]
             >sqrt(B_1)/[32sqrt(B_0)].             (5)

Summing these distinct vertex summands accounts for **every** new hub, including vertices joined to one another within `N_0`. Such internal edges may appear at both endpoints in the old surplus formula; (5) uses exactly that already defined vertex sum and does not introduce a second independent edge budget.

The finite all-hub bound is

    h_1<=h_0+32Z_0sqrt(B_0/B_1)
         <=h_0+32Z_bar sqrt(B_0/B_1).              (6)

No hub-count bound at `B_0` is reused at `B_1` without this moderate-vertex term. Strict inequalities in the nonempty case can be weakened to the displayed nonstrict bound, covering an empty new set and `Z_0=0`.

Because `D<B_1`, the same retained matching remains entirely within the new nonhub set. The repartition itself loses no additional matching mass and changes no graph degree or index. Its new unused-surplus quantity is generally different; (6) does not identify it with `Z_0`.

## 3. Explicit finite sufficient conditions for positivity

One convenient sufficient condition is

    D<B_1<=B_0,
    B_1>=4h_0,
    B_1^(3/2)>=128Z_bar sqrt(B_0).                 (7)

The first two imply (4). Dividing (6) by `B_1`, the last two conditions respectively bound the old-hub contribution and the newly admitted contribution by `1/4`. Thus

    h(B_1)/B_1<=1/2<1.                             (8)

This proves finite positivity of the lower-threshold hub-normalization factor. It also records how much unused surplus must be small relative to a proposed threshold. Merely knowing `h_0/B_0<1` would not establish (7).

## 4. Conditional natural-cutoff specialization at exponent 5/9

Use the constants from the joint and one-half schedule reports:

    M_0=10^8, C_inc=11712, G_0=10^12,
    A=G_0^4, F_0=A^12.

Assume explicitly that

    R<=K_*F^(2/3), F>=F_0,
    B_0=M_0F^(2/3), D=AF^(1/3),
    ell=F-f<=117F^(5/6),                           (9)

where the retained matching is a restriction of an original optimum supported at this actual original-degree cutoff. This retained state is what the one-half candidate constructs; until that construction has independent acceptance it is a stated hypothesis here, not an already promoted universal premise.

Since `F^(1/6)>=A^2>117M_0^2`, (9) implies the joint lemma's stronger `ell<=F/M_0^2`. Also `A<=F^(1/6)`. Its finite conclusion gives

    E_0<=C_E F^(1/2),
    C_E=702+10sqrt(M_0 A),

    h_0<=C_H F^(1/2),
    C_H=2A+(2C_inc/M_0)C_E.                        (10)

For the latter, use `h_0<=2D+(2C_inc/M_0)E_0` and `F^(1/3)<=F^(1/2)`. Furthermore `L_0=sqrt(M_0 A)F^(1/2)`, so (3) gives

    Z_bar<=C_Z F^(1/2),
    C_Z=1404+24sqrt(M_0 A).                         (11)

Choose the explicit absolute multiplier

    T_0=max{1,A+1,4C_H,(128C_Zsqrt(M_0))^(2/3)},
    F_1=max{F_0,(2T_0/M_0)^9},
    B_1=T_0F^(5/9).                                (12)

For `F>=F_1`, `B_1<=B_0/2` by the last threshold condition, so this is a genuinely smaller threshold. The choice `T_0>A` gives `D<B_1`. The other two conditions in (7) follow from

    4h_0<=4C_HF^(1/2)<=T_0F^(5/9)=B_1,

    128Z_bar sqrt(B_0)
       <=128C_Zsqrt(M_0)F^(5/6)
       <=T_0^(3/2)F^(5/6)=B_1^(3/2).

Therefore (8) holds at `B_1=T_0F^(5/9)`, with no uncontrolled newly admitted moderate hubs. All constants and sufficient thresholds are absolute and finite. No numerical parameter search was used.

More generally, if `h_0=O(F^(1/2))`, `Z_0=O(F^(1/2))`, and `B_0=Theta(F^(2/3))`, equation (6) gives

    h(F^beta)/F^beta
      =O(F^(1/2-beta)+F^(5/6-3beta/2))

whenever the old-hub condition in (4) holds. Thus every fixed `beta>5/9` has eventual normalization ratio tending to zero under those quantitative hypotheses; the endpoint `beta=5/9` is covered by the explicit large multiplier in (12).

## 5. Qualitative sharpness alone does not control the lower count

The quantitative old-surplus hypothesis is necessary for this argument. It cannot be replaced by an assertion of a sharp limiting ratio and near-full retained matching alone.

Fix `1/3<beta<2/3`, and let even integers `t` tend to infinity. Start with the credited matched `K_(t^3,t)` family and take its disjoint union with a clique of even order

    k=2ceil(t^(3beta)).

Both components have perfect matchings, so exactly

    F=(t^3+t+k)/2.

Their additive original Randić index is

    R=t^3/[2(t+1)]+t^(5/2)/sqrt(t+1)+k/2.

Since `k=o(t^2)`, this sequence still has `R/F^(2/3)->K_*`. For the lower threshold `B_1=F^beta`, the original main core degrees `t+1` are below `B_1`, while all clique degrees `k-1` and the `t` original hub degrees `t^3` exceed it eventually. Hence

    h(B_1)=t+k,
    h(B_1)/B_1 ->2^(1+beta)>1.                    (13)

At the larger threshold `B_0=M_0F^(2/3)`, only the original `t` hubs are above the threshold eventually; all clique vertices were moderate nonhubs. Thus a small old hub count alone does not exclude the new clique population.

There is also a near-full retained restriction at a natural degree cutoff. Choose an original perfect matching that matches the `t` original hubs across to endpoints of `t/2` core pairs, retains the other core pairs, and perfect-matches the clique. At `D=2F^(1/3)`, the retained mass is `(t^3-t)/2` eventually; all cross matching edges and clique matching edges are removed. The lost mass is `t+k/2=o(F)`.

This example does not satisfy the needed one-sided class `R<=K_*F^(2/3)` eventually. In fact the original sharp-family deficit is `O(t)`, while adding the clique contributes `k/2` to `R` and only `O(k/t)` to the leading expression; since `k/t->infinity`, the resulting index is above that expression. Thus (13) does not contradict (9)-(12). It shows exactly why qualitative sharpness, an old-threshold count, and qualitative retained mass do not provide the desired finite bootstrap by themselves.

## 6. Structural boundary and handoff

The new finite conclusions are the actual-surplus upper bound (2)-(3), complete new-hub accounting (5)-(6), and the sufficient lower-threshold conditions (7)-(8), with the explicit conditional `5/9` specialization. Their proofs do not infer any rate from qualitative rectangle stability.

This establishes a lower threshold at which the factor `sqrt(1-h(B)/B)` is well defined and uniformly positive. It does not establish that its resulting error is small enough for a better Randić remainder. Rebuilding the paid ledger at `B_1` changes the internal/cross partition, its unused surplus, and its slack. The old `Z_0` cannot simply be retained as an additional independent credit in that new ledger. Nor does the condition `h(B_1)/B_1<=1/2` alone give an error tending to zero at a prescribed polynomial rate.

Accordingly no exponent below the one-half candidate, no improved all-graph theorem, no optimal hub threshold, and no full-graph classification is claimed. A further improvement needs a joint weighted estimate or a separately controlled new-threshold slack; mere scalar envelope optimization is not supplied here. Independent exact-artifact review is required before promotion.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "finite downward hub-threshold surplus bootstrap",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Actual-surplus square, every moderate-vertex charge, finite sufficient conditions and explicit specialization derived."], "limits": ["New lemmas await independent audit; natural-cutoff state is an explicit hypothesis."]},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned note written; structural positivity separated from a new remainder claim."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Exact source identifiers, finite constants, and explicit qualitative counterexample."], "limits": ["No numerical or literature diagnostics."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current shared guidance read; bounded symbolic-only no-delegation task followed."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Own output file; input reports and core untouched."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Finite bootstrap and precise remaining boundary delivered for review."], "limits": ["No integration or publication in this assignment."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed proof or recovery action arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Distinguishes actual unused surplus from its lower envelope and accounts for all newly admitted hubs."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical content and source identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Conditional structural theorem, qualitative obstruction, and unproved remainder improvements separated."], "limits": []}
  },
  "decision": "ready"
}
```
