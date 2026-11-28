# A finite small-branch selector at three-fifths, and its sharp-family limit

Written 2026-11-28. Bounded symbolic exploration. **Candidate finite selector and obstruction, pending independent exact-artifact review.** A quantitative old natural-cutoff state selects the small quadratic branch at a lower hub threshold `B_1=T F^(3/5)`, with explicit finite sufficient conditions. No continuity through degree-threshold jumps is assumed. All newly admitted hubs are counted, and a loaded-volume argument preserves positive cross volume at the lower threshold.

The same sharp family shows that the specific small-branch promise `E<=B^2/(2C_quad F^(2/3))` is false at every fixed lower power `B=T F^beta` with `1/3<beta<3/5`. This is a limit of that slack/selector, not a graph remainder obstruction. No new universal exponent follows; the matching-exception times surplus barrier remains.

## Scope, sources and plan

Canonical live Warp Speed guidance, engineering principles and quality contracts were reread. No graph-research project adapter was found. The selected principles were exact input contracts, proof of both acceptance and rejection, and a replayable bounded handoff. This is an isolated symbolic task under the lead's existing research workflow; no new control plane or research pool is created.

Directly read and hash-checked mathematical inputs:

- `overnight-randic-top-hub-payment.md`, SHA-256 `6edc500d0c66d969cd213071c0a87b57c59f49e62186ded8e0295e6b4a2e39f8`.
- `overnight-randic-weighted-row-frontier.md`, SHA-256 `f0c6a5fcd445ce2e5a35404754efbbd4eba8d1f11bdb0e01fa57fe7f81c4aadb`.
- `overnight-randic-lower-hub-threshold.md`, SHA-256 `beb32da75e23fc2ad51016a2e98c820977024bb273476bf8154f10ae2588da95`.

The first two are accepted exact-source inputs for this task; the third's original-surplus moderate-row count was independently audited in this agent's preceding assignment. Its finite inequality is restated below. No qualitative spectral or rectangle rate is used.

Plan: specify a quantitative old state; account for the full lower partition; bound the new slack independently of itself; verify the small-branch promise; test whether the same promise can hold farther below; retain the separate matching-exception boundary. All stages below were completed symbolically. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, parameter search, source/core edit, compilation, publication, commit, contact or delegate was used. Only this assigned note was written. Independent review and integration remain separate; historical novelty is unassessed.

## 1. Finite old-state hypotheses

Put `K_*=3/2^(1/3)` and `C_q=3*10^9`. Fix positive absolute constants

    M>=400, d_0>=1, L, C_H, C_Z, C_K>0, c_*>=1/6.

Suppose `F>=1`, `R<=K_*F^(2/3)`, and a restriction of one original optimal matching has positive mass f, total original loss `ell=F-f`, and support at original degrees at most

    D=d_0 F^(1/3),
    f>=F/2,          ell<=L F^(5/6).

At the old threshold `B_0=M F^(2/3)`, write `H_0={d>B_0}`, `c_0=e(H_0,V minus H_0)`, and `h_0=|H_0|`. Let K_0 be its exact unloaded cross-volume defect and Z_0 its explicit positive-surplus vertex sum from the accepted original paid ledger. Assume the quantitative estimates

    c_0>=c_*F^(4/3),
    K_0<=C_K F^(7/6),
    h_0<=C_H F^(1/2),
    Z_0<=C_Z F^(1/2).                                 (1)

These are explicit old-state requirements, not consequences of the quadratic inequality. Such fixed constants are available at the previously controlled natural-cutoff state: the accepted joint input gives a bound on its old slack, hence `K_0<=11664F^(2/3)E_old`, and the old-surplus square gives `Z_0<=2E_old+4L_old`. The old cross lower bound is deliberately strong enough that the new bound below is at least `F^(4/3)/12`, matching the accepted quadratic constants. It is available after a finite enlargement: `ell<=L F^(5/6)` gives `f>=3F/4` when `F^(1/6)>=4L`; hence `Y_0>=3F^(4/3)/8`. Also `S_0<=C_SF^(7/6)` with `C_S=sqrt(432C_Zsqrt(d_0M))`, by `S_0^2<=8sqrt(DB_0)Z_0Y_0` and `Y_0<=54F^(4/3)`. If additionally `F^(1/6)>=8C_S`, then `c_0=Y_0-S_0>=F^(4/3)/4`, so one may take `c_*=1/6`. The exact numerical old-state choices are not needed here; only the independently checkable inequalities (1), including the stated `c_*>=1/6`, are used.

## 2. Choose constants and a finite admissible range

Choose a fixed multiplier

    T>=max{1,4d_0,(24C_q sqrt(d_0))^(2/5)},
    B_1=T F^(3/5),
    H_*=C_H+32C_Z sqrt(M/T),
    P_*=H_*^2/[2sqrt(c_*/2)].

Require F to satisfy the following finite power inequalities:

    F^(1/6)>=2C_K/c_*,
    F^(1/10)>=2C_H/T,
    F^(1/15)>=max{2T/M,2H_*/T,16C_q sqrt(d_0T)/T^2},
    F^(4/15)>=2H_*^2/c_*,
    F^(1/30)>=24C_q L/T^2,
    F^(2/15)>=8C_q P_*/T^2.                            (2)

All constants are fixed before choosing the graph, and every left exponent is positive. Thus one finite absolute threshold suffices for fixed old-state constants. These conditions are not optimized or claimed practical.

## 3. Count every new row and preserve loaded cross volume

Equations (2) give `B_1<=B_0/2`, `B_1>=2h_0`, and `D<B_1`. The retained matching therefore remains unchanged while the hub set grows from H_0 to `H_1={d>B_1}`.

For completeness, a new hub v lies in the old nonhub side, has degree `d_v>B_1`, and has at most h_0 old hub neighbors. Thus its old internal degree exceeds `d_v/2`, and its own old Z_0 summand exceeds `sqrt(B_1)/(32sqrt(B_0))`. Summing all new vertices gives the reviewed finite count

    h_1<=h_0+32Z_0sqrt(B_0/B_1)
       <=C_HF^(1/2)+32C_Zsqrt(M/T)F^(8/15)
       <=H_*F^(8/15).                                 (3)

No newly admitted moderate row or old hub is omitted.

The new cross count cannot simply be identified with c_0, because edges may become hub-internal. Instead use the same original matching loads. All positively loaded vertices have degree at most D and stay nonhubs. Their loaded cross incidences can only increase when the hub set grows. Therefore

    c_1>=C_load,1>=C_load,0=c_0-K_0
       >=(c_*/2)F^(4/3),                              (4)

where the last step uses the first condition in (2). This explicitly pays the possible loss of old unloaded cross edges and proves positive c_1 before invoking its reciprocal or spectral quantities. In particular `c_1>=F^(4/3)/12` because `c_*>=1/6`. Also `c_1<=m<=18F^(4/3)` and `Y_1<=3m<=54F^(4/3)`.

By (2)-(3), `h_1<=B_1/2` and `h_1^2<=c_1`. Simplicity gives `2e(H_1)<=h_1^2`, so

    lambda_1=sqrt(c_1/[c_1+2e(H_1)])>=1/sqrt(2).

Also `eta_1=sqrt(D/B_1)=sqrt(d_0/T)F^(-2/15)<=1/2`, hence `A_1=1-eta_1>=1/2`. Thus all finite hypotheses of the top-hub quadratic estimate have now been verified from the old state without assuming a small new slack.

Old Z_0 is used here only to bound a graph parameter, the number of new rows. It is not added as an extra credit to the new partition's paid ledger. The latter has its own Z_1. No old-plus-new surplus subtraction or unchanged-surplus claim occurs.

## 4. Independent upper bound selects the small branch

Let `P_1=(e(H_1)/sqrt(c_1)-R_H1H1)_+`, and use the new original-hub slack

    E_1=R+2sqrt(DB_1)+P_1-K_*A_1^(1/3)f^(2/3)>=0.

Before using any quadratic feedback, (3)-(4) give

    P_1<=h_1^2/(2sqrt(c_1))<=P_*F^(2/5).               (5)

The exact slack definition and the positive-factor bound then give the independent estimate

    E_1<=3L F^(1/2)
       +3sqrt(d_0/T)F^(8/15)
       +2sqrt(d_0T)F^(7/15)+P_*F^(2/5).              (6)

This contains no E_1 on its right side. The choice of T bounds its eta coefficient by `T^2/(8C_q)`. The last three appropriate conditions in (2) bound each of the other three terms by the same coefficient times `F^(8/15)`. Consequently

    E_1<=[T^2/(2C_q)]F^(8/15)
       =B_1^2/(2C_qF^(2/3)).                         (7)

The accepted top-hub source also gives `E_1<=A_base+b_quad E_1^2`, where `b_quad=C_q F^(2/3)/B_1^2`. Equation (7), independently proved, now justifies its small-branch implication

    E_1<=2A_base.

The selector is valid at the lower exponent three-fifths, but it is not based on repeatedly solving the quadratic or assuming continuity in B. Every partition change is accounted for by (3)-(4), and all positivity conditions precede use of the new paid slack.

## 5. Sharp-family failure of the same promise below three-fifths

The specific promise (7) cannot hold uniformly at every smaller power. Fix `d_0>2^(1/3)`, `T>0` and `1/3<beta<3/5`. On the credited matched `K_(t^3,t)` family with independent hubs and even t, take

    F=(t^3+t)/2,       D=d_0F^(1/3),       B=TF^beta.

For large t, the original hubs are exactly the t degree-`t^3` vertices and all degree-`t+1` core vertices are nonhubs. The retained restriction of the usual perfect matching has `f=(t^3-t)/2`, hence `ell=t`. Here `c=t^4`, `e(H)=0`, `P=0`, `lambda=1`, and the finite top-hub assumptions hold eventually. The actual deficit is order t, whereas the relative matching-exception factor has `eta=sqrt(d_0/T)F^(1/6-beta/2)`.

Expanding only this explicit family gives

    E=R+2sqrt(DB)-K_*(1-eta)^(1/3)f^(2/3)
      ~[K_*/3]sqrt(d_0/T)F^(5/6-beta/2).               (8)

Indeed eta tends to zero; its second-order term is smaller; the mass-loss contribution to the leading factor is O(1); the known actual deficit is `O(F^(1/3))`; and `sqrt(DB)` has the strictly smaller exponent `1/6+beta/2` because beta is below two-thirds. Thus (8) has no cancellation by another leading term.

It follows that

    b_quad E
      ~[C_qK_*sqrt(d_0)/(3T^(5/2))]
                                      F^(3/2-5beta/2)
      ->infinity.                                    (9)

Therefore `E<=1/(2b_quad)` is actually false on this sharp graph sequence for each fixed beta below three-fifths. This is not merely failure of the coarse proof to show it. The new E definition itself includes a matching-exception loss of that order. At beta equal to three-fifths, the ratio has a fixed coefficient that can be reduced by increasing T, consistently with the finite selector above.

This sequence also satisfies the qualitative and coarse old-state bounds with fixed constants at `B_0=MF^(2/3)`; the obstruction is not repaired merely by asserting that an old near-full state exists. Equation (9) concerns the particular small-branch promise and projected quadratic coefficient, not every possible way to exploit actual hub credit.

## 6. Remainder boundary and stopping decision

At the selected lower threshold, the matching-exception allowance is order `F^(8/15)`, while the surplus cost is order `F^(7/15)`. This is not an improvement over the accepted one-half universal remainder. Independently of the hub selector, the exact product

    [F^(2/3)sqrt(D/B)]sqrt(DB)=F^(2/3)D

forces their separate maximum to be at least `F^(1/3)sqrt(D)`, hence order `F^(1/2)` at natural D. A stronger result must change or jointly pay those two allowances; selecting a quadratic branch alone does not do that.

The new deliverables are a finite conditional selector at three-fifths and an actual sharp-family obstruction to this same promise below three-fifths. No improved universal exponent, optimal threshold in all proof methods, universal one-third bound, novelty or graph classification is claimed. The branch stops at that explicit finite boundary.

## Validation receipt

Self-review checked every old-to-new row charge, loaded cross-count monotonicity, all original matching losses, finite threshold exponents, lambda positivity, the independent P bound, equal allocation of the four terms in (6), and the noncancelling explicit-family asymptotic. Source and whitespace hashes accompany handoff. New deductions await independent exact-artifact audit; this receipt is a record of bounded delivery, not external validation.
