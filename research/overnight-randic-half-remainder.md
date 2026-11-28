# A controlled finite schedule gives a conditional one-half Randić remainder

Written 2026-11-28. **Candidate theorem, pending independent acceptance of this exact artifact:** there is an absolute constant `C` such that every finite simple graph satisfies

    R>=[3/2^(1/3)]F^(2/3)-C F^(1/2).                  (1)

The proof below supplies explicit constants, a finite schedule for each graph, and a uniform bound on every prefix's total original matching loss. It does not take a limit inside stage-dependent constants. This candidate is not promoted before independent review.

The joint input is `overnight-randic-joint-incidence.md`, exact SHA-256
`65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17`.
It was provisional when this continuation began. Before delivery the research lead confirmed two independent exact-source PASS audits, with no corrections; it is now an accepted dependency. Those are internal mathematical audits, not external human refereeing. The finite tail input is in `overnight-randic-adaptive-remainder.md`, SHA-256
`aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61`, and restated in the accepted endpoint source `overnight-randic-endpoint-remainder.md`, SHA-256
`93338550c5f69dcabc70ab5dbb3cc2f96564c875ea06e7804b088976f77f5cf4`.

## Scope, plan, and actual work

Plan: state the exact finite joint and tail inputs; initialize by original degree counting; bound the new total-loss recurrence along a finite two-thirds-power schedule; close the stronger mass-loss hypothesis at every prefix; use the final paid certificate for the actual deficit; extend one absolute constant to all masses.

One symbolic continuation was performed. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, parameter search, source/core edit, publication, commit, compilation, contact, or delegation. Only this assigned note is written. The 25-minute budget is a bound, not a claimed duration. Parent integration remains separate; the project adapter is absent. No historical novelty, optimal remainder, or universal one-third correction is claimed.

## 1. Finite inputs and fixed notation

Put `K_*=3/2^(1/3)`. It suffices to treat graphs with

    R<=K_*F^(2/3),                                    (2)

since the complementary class already exceeds the desired leading expression. In this class `K_*<3` and `m<=2R^2` give

    m<=18F^(4/3).                                     (3)

All degrees remain original. Fix one original optimal fractional matching of mass `F`. Every later matching is its restriction to edges whose two endpoint degrees are at most the current cutoff. Write `f` for retained mass and `ell=F-f` for **all** mass removed since the original optimum.

Use the absolute constants

    M_0=10^8, C_inc=11712, G_0=10^12,
    A=G_0^4, F_0=A^12.                               (4)

Initially assume `F>=F_0`. In particular `F>=M_0^30`, since `F_0=10^576` and `M_0^30=10^240`.

At a current cutoff choose

    D=F^(1/3)s,  1<=s<=F^(1/6),
    B=M_0F^(2/3), H={d>B}, N=V minus H, h=|H|,
    eta=sqrt(D/B), delta=h/B,
    A_0=1-eta, kappa=sqrt(1-delta), L_0=sqrt(DB).

The hub threshold `B` is constant throughout this graph's schedule. Let `c=e(H,N)`, let `ell_v` be retained loads, and define

    U=sum_e z_e/sqrt(d_ud_v), T=sum_e z_e sqrt(d_ud_v),
    S=sum_v ell_v d_N(v), Y=c+S<=3m,
    E_0=R+2kappa^2L_0
           -K_* A_0^(1/3)kappa^(2/3)f^(2/3).

The finite joint-incidence input states that, whenever the current retained matching also satisfies

    ell<=F/M_0^2,                                    (5)

all relevant factors are positive, `f>=F/2`, `eta,delta<1/2`, and

    0<=E_0<=6ell F^(-1/3)
                         +10sqrt(M_0)F^(1/2)sqrt(s),  (6)
    h<=2D+(2C_inc/M_0)E_0.                           (7)

Its proof retains cross-load defect and spectral rectangle error. These are genuine incidence estimates, not a reoptimization of the separate `F^2/B^2` and `sqrt(DB)` envelopes.

The finite tail input states that retained matching mass on edges with an endpoint degree above `M` is at most

    12E_0Y^2/[(1-eta)f^2M],  provided M>=8T/f.         (8)

This is a bound on actual fractional matching weights. All mass removed before forming the current retained matching must be added separately. The proof below establishes (5) inductively before every invocation of (6)-(8).

## 2. A finite recurrence for total original mass lost

Under the current hypotheses, `T<=m`, `Y<=3m`, `f>=F/2`, and `eta<1/2`. Equations (3) and (8) therefore give

    T/f<=36F^(1/3),
    12Y^2/[(1-eta)f^2]<=279936F^(2/3).                (9)

For a next cutoff `M=F^(1/3)s_next` with `s_next>=288`, the tail condition holds. Substitute (6) into (8)-(9). Newly removed retained mass is at most

    1679616 ell/s_next
       +2799360sqrt(M_0)F^(5/6)sqrt(s)/s_next.        (10)

The first coefficient is `6*279936`; the second is `10*279936`. Both are below `G_0=10^12`: in the second, `sqrt(M_0)=10^4` and the coefficient is `27993600000`.

Normalize cumulative original loss by

    L=ell/F^(5/6).

Adding previous loss to newly removed mass gives the finite recurrence

    L_next<=(1+G_0/s_next)L+G_0sqrt(s)/s_next.        (11)

The term multiplying `L` includes the effect of losses incurred before this restriction. They are not reset, restored, or replaced by the new tail estimate.

## 3. Initialization and a finite two-thirds-power schedule

Initially restrict the original optimum to

    D_0=F^(1/2)=F^(1/3)s_0, s_0=F^(1/6).

Original high-degree vertex counting gives

    ell_0<=2m/D_0<=36F^(5/6), L_0^(loss)<=36.         (12)

Because `F>=A^12`, `s_0>=A^2`. Repeatedly replace `s` by `s^(2/3)` while `s>A^(3/2)`. This process terminates after a finite number of steps: successive values are `s_0^((2/3)^j)` and eventually lie below the fixed number `A^(3/2)>1`.

Let `s_J` be the last intermediate value. If intermediate steps occur, then

    A<s_J<=A^(3/2).

Append one final cutoff multiplier `A`. Thus every next multiplier is at least `A>288`, every cutoff decreases, and all current values satisfy `1<=s<=s_0=F^(1/6)`. The same original matching is restricted at every step. If one started exactly at the stopping threshold there would simply be no intermediate step before the final cutoff; the estimates below also cover that empty intermediate sum.

## 4. Uniform bounds on forcing and amplification

For an intermediate step, the exact forcing identity is

    sqrt(s)/s_next=s_next^(-1/4),

because `s_next=s^(2/3)`. In reverse order its endpoints are `s_J^((3/2)^r)`. Bernoulli's inequality gives `(3/2)^r>=1+r/2`. Hence the finite intermediate sums are bounded by geometric series:

    sum_intermediate 1/s_next
      <=sum_(r>=0)A^(-1-r/2)=1/(A-sqrt(A)),

    sum_intermediate sqrt(s)/s_next
      <=sum_(r>=0)A^(-1/4-r/8)
       =1/(A^(1/4)-A^(1/8))
       =1/(G_0-sqrt(G_0)).                           (13)

The appended final step contributes `1/A` to the first sum. Since its previous value is at most `A^(3/2)`, it contributes at most `A^(-1/4)=1/G_0` to the second. Consequently the whole finite schedule and every prefix obey

    sum 1/s_next<3/A,
    G_0 sum sqrt(s)/s_next
      <=G_0/[G_0-sqrt(G_0)]+1<3.                   (14)

Here `sqrt(A)>2` proves the first strict inequality, and `sqrt(G_0)>2` proves the second. The multiplicative amplification in (11) is at most

    product(1+G_0/s_next)
      <=exp(G_0 sum1/s_next)<exp(3G_0/A)
       =exp(3/G_0^3)<3.                             (15)

Unrolling (11), with nonnegative terms and (12), proves for every valid finite prefix

    L<3(36+3)=117,
    ell<117F^(5/6).                                 (16)

These constants are independent of the length of the schedule, `F`, the graph, and the chosen original optimum. Infinite geometric series in (13) only bound finite sums; no infinite matching-restriction process is used.

## 5. Stronger mass bootstrap at every prefix

To justify (6), one needs (5), which is stronger than `f>=F/2`. The choice of threshold verifies it uniformly:

    F^(1/6)>=A^2=G_0^8>117M_0^2.                    (17)

For example `117M_0^2=117*10^16<10^19`, whereas `G_0^8=10^96`. Initialization (12) therefore satisfies (5).

Now assume (5) before a particular restriction. The current `D,B,F` satisfy every stated joint-input hypothesis, so (6)-(10) hold and the next recurrence step is valid. The valid-prefix bound (16), together with (17), then gives

    ell_next<117F^(5/6)<F/M_0^2.

This proves the stronger condition at the next stage, closing a finite induction. In particular `f>F/2` and `M>=8T/f` hold wherever the tail estimate is applied. The cutoffs remain within the specified interval and positivity holds throughout. There is no appeal to the final retained mass to validate an earlier step.

## 6. The final paid certificate bounds the deficit itself

An upper bound on `E_0` alone would not imply an upper bound on the deficit. We use the original finite certificate explicitly.

Let `Def=K_*F^(2/3)-R>=0` in the class (2). From the exact definition of `E_0` and the elementary product-loss estimate,

    Def<=3ell F^(-1/3)
       +3F^(2/3)(eta+delta)+2L_0-E_0.               (18)

The estimate follows because the relative leading-factor loss is at most `eta+delta+ell/F`, `K_*<3`, and `2kappa^2L_0<=2L_0`. Retain the final `-E_0` term.

Using `B=M_0F^(2/3)` and (7),

    3F^(2/3)delta=3h/M_0
      <=6D/M_0+(6C_inc/M_0^2)E_0.

Since `6C_inc/M_0^2<1`, the net coefficient of `E_0` in (18) is negative and can be discarded. Therefore

    Def<=3ell F^(-1/3)+3F^(2/3)eta+2L_0+6D/M_0.

At `D=F^(1/3)s`, the last three terms are at most

    [3/sqrt(M_0)+2sqrt(M_0)+6/M_0]
                              F^(1/2)sqrt(s)
       <=5sqrt(M_0)F^(1/2)sqrt(s).                  (19)

The estimate on `D` uses `s<=F^(1/6)`, and the coefficient bound holds for `M_0>=4`.

The final multiplier is `s=A`, and (16) bounds its total original loss. Equations (18)-(19) prove the explicit candidate bound

    R>=K_*F^(2/3)-C_large F^(1/2), F>=F_0,
    C_large=351+5sqrt(M_0 A).                         (20)

Here `351=3*117`. The complementary class to (2) already satisfies (20). This final deduction uses the joint hub count, not an invalid inference that the deficit is bounded merely by the slack.

## 7. One absolute constant covers every mass

For `0<F<F_0=A^12`,

    K_*F^(2/3)/F^(1/2)=K_*F^(1/6)<3A^2.

Since `R>=0`, taking

    C=351+5sqrt(M_0 A)+3A^2                          (21)

handles this entire bounded interval and preserves (20) above it. At `F=0`, the graph has no edge and `R=0`, so (1) holds immediately. Thus (21) is an explicit absolute candidate coefficient for the all-graph formulation.

The constants and `F_0=10^576` are deliberately coarse symbolic choices, not practical estimates or results of a numerical search.

## Boundary and validation

This completes the proposed finite schedule using the exact accepted joint-incidence dependency. It establishes every cumulative-loss, range, positivity, and tail hypothesis before use and does not need a uniform limit of fixed-stage constants. It differs from the old endpoint proof through the genuinely joint hub estimate; the scalar square-root payment itself has not been reoptimized.

The known necessary correction scale remains `F^(1/3)`. No optimality of exponent `1/2`, universal one-third bound, zero-error finite leading inequality, historical novelty, edited-graph comparison, or full-graph structural classification is claimed. This artifact still needs independent exact-artifact acceptance before any promotion; acceptance of its dependency does not substitute for reviewing the new schedule.

Self-review checked original counting initialization, both recurrence coefficients, all previous matching losses, reverse two-thirds-power geometric sums, appended final step, uniform amplification, the stronger bootstrap (5), the final negative slack coefficient, the actual-deficit rather than slack conclusion, and the explicit bounded-mass extension.

## Quality receipt

```json
{
  "schema_version": 1,
  "subject": "conditional uniform one-half remainder finite schedule",
  "evaluated_at": "2026-11-28",
  "dimensions": {
    "correctness": {"status": "pass", "evidence": ["Finite recurrence, prefix estimates, stronger induction and actual-deficit certificate derived explicitly."], "limits": ["Uses exact accepted joint-incidence dependency; the new theorem requires independent acceptance."]},
    "scope_discipline": {"status": "pass", "evidence": ["Only assigned note written; no premature theorem promotion."], "limits": []},
    "evidence_strength": {"status": "pass", "evidence": ["Fixed dependency hash, explicit constants and complete finite accounting."], "limits": ["No numerical or literature diagnostics."]},
    "policy_compliance": {"status": "pass", "evidence": ["Current shared guidance read; bounded symbolic-only no-delegation task respected."], "limits": ["Project adapter absent."]},
    "collision_avoidance": {"status": "pass", "evidence": ["Own output path; accepted dependency and core untouched."], "limits": []},
    "delivery_completeness": {"status": "pass", "evidence": ["Conditional theorem with exact acceptance boundary delivered for independent review."], "limits": ["No integration or publication in this assignment."]},
    "recovery_quality": {"status": "not_exercised", "evidence": [], "limits": ["No failed proof or recovery action arose."]},
    "learning_quality": {"status": "pass", "evidence": ["Records why the stronger mass bootstrap and final negative slack term are essential."], "limits": []},
    "privacy_safety": {"status": "pass", "evidence": ["Mathematical content and source identifiers only."], "limits": []},
    "reporting_truthfulness": {"status": "pass", "evidence": ["Candidate conclusion and accepted dependency distinguished from an already promoted universal theorem."], "limits": []}
  },
  "decision": "ready"
}
```
