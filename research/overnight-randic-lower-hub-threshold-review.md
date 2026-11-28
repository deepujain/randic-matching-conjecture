# Independent audit of the lower hub-threshold surplus bootstrap

Written 2026-11-28. **Verdict: PASS at the exact source below.** The upper bound on the explicit old surplus, accounting for every newly admitted moderate hub, finite positivity criterion, conditional five-ninths threshold and disjoint-clique obstruction reconstruct correctly. No mathematical correction is requested.

This is a symbolic audit, not formal verification, external human peer review or a literature-priority assessment. It does not promote a new remainder exponent or transfer unused credit between different threshold ledgers.

## Artifact and boundary

Audited `overnight-randic-lower-hub-threshold.md`, SHA-256:

`beb32da75e23fc2ad51016a2e98c820977024bb273476bf8154f10ae2588da95`.

The complete source was read. The finite paid and joint inputs were directly read and audited in preceding assignments, including joint source `65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17` and completed one-half schedule `17b1e74921b03af533c28e27f47737f2e20ab3d198b2911326a63f64ef32132f`. The present source states its natural-cutoff retained state as a hypothesis; this audit does not substitute a qualitative retained-mass assertion for it.

Only this review was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, source/core edit, compilation, publication, commit, contact or delegation was performed.

## 1. Upper bound on the explicit old surplus

The paid inequality and scalar minimum give

    E_0>=Z_0+2kappa_0^2L_0
                      -kappa_0(sqrt(Y_0)-sqrt(c_0)).

The exact reciprocal identity bounds the parenthesized difference by `S_0/sqrt(Y_0)`. The existing finite relation `S_0^2<=8L_0Z_0Y_0` then gives

    E_0>=[sqrt(Z_0)-kappa_0sqrt(2L_0)]^2.

The expansion has the correct mixed coefficient and sign. It follows that `sqrt(Z_0)<=sqrt(E_0)+kappa_0sqrt(2L_0)`, hence `Z_0<=2E_0+4kappa_0^2L_0`. This bounds the explicit defined surplus rather than merely its lower envelope `S_0^2/(8L_0Y_0)`. It remains valid at `c_0=0`; positive retained mass ensures `Y_0>0`.

The argument does not require Z_0 to equal an unaltered sum of original unused-edge index weights. It is exactly the nonnegative vertex-sum quantity defined by the paid ledger, and every following charge uses that same quantity.

## 2. Every new hub is paid at the old threshold

A newly admitted vertex lies in `N_0`, has original degree `d_v>B_1`, and has at most `h_0` neighbors in `H_0`. Under `B_1>=2h_0`, this yields `q_v>=d_v-h_0>d_v/2`. The exact old summand satisfies

    Z_(0,v)>=q_v^2/[8sqrt(B_0)d_v^(3/2)]
             >sqrt(d_v)/[32sqrt(B_0)]
             >sqrt(B_1)/[32sqrt(B_0)].

The first inequality uses `c_v<=d_v`, so its degree denominators and directions are correct. All original degrees remain fixed. Each new hub supplies a distinct vertex summand; edges between new hubs are already represented in the old sum and are not charged as a separate independent edge budget.

Summing gives `h_1<=h_0+32Z_0sqrt(B_0/B_1)`, including an empty new set and zero old surplus. No moderate hub is omitted. Since `D<B_1`, this repartition keeps the same retained matching without further removed mass, but it does not keep the same new surplus formula. The source preserves that distinction.

## 3. Finite normalization positivity

The sufficient condition `B_1>=4h_0` bounds the old count contribution to `h_1/B_1` by one-quarter. The condition `B_1^(3/2)>=128 Z_bar sqrt(B_0)` bounds the newly admitted contribution by one-quarter. Thus `h(B_1)/B_1<=1/2`, while also satisfying the weaker counting assumption `B_1>=2h_0`. The requirements `D<B_1<=B_0` are retained explicitly, and all thresholds are positive.

This establishes positivity of the lower-threshold factor. It does not by itself make the factor loss of any prescribed asymptotically smaller order.

## 4. Explicit natural-cutoff specialization

The stated threshold `F>=F_0=A^12` gives `F^(1/6)>=A^2>117M_0^2`. Therefore the hypothesized cumulative loss `ell<=117F^(5/6)` meets the joint input's stronger requirement `ell<=F/M_0^2`, and the actual cutoff multiplier A lies within its prescribed range.

Substitution gives precisely

    E_0<=[702+10sqrt(M_0A)]F^(1/2)=C_EF^(1/2),
    h_0<=[2A+(2C_inc/M_0)C_E]F^(1/2)=C_HF^(1/2).

The first constant is `6*117`; the second safely replaces `F^(1/3)` by `F^(1/2)`. Also `L_0=sqrt(M_0A)F^(1/2)`, so the surplus upper bound gives `C_Z=1404+24sqrt(M_0A)` exactly.

For `B_1=T_0F^(5/9)`, the source's `F>=F_1` implies `F^(1/9)>=2T_0/M_0`, hence `B_1<=B_0/2`. The choice `T_0>A` gives `D<B_1`. Its remaining two lower bounds give `B_1>=4h_0` and

    B_1^(3/2)>=128C_Zsqrt(M_0)F^(5/6)
                              >=128Z_bar sqrt(B_0).

Thus all sufficient conditions hold on the explicit finite range. There is no implicit reuse of the old hub-count estimate at the new threshold, no uncounted moderate population and no lower-threshold ledger assumed merely from this structural count.

The exponent balance in the general displayed estimate is correct: dividing the new-hub term by `F^beta` gives power `5/6-3beta/2`, and the old count gives `1/2-beta`. For genuinely lower power thresholds one applies this within `5/9<beta<2/3`; beyond the old threshold the count is already bounded by the old hub count. This does not weaken the explicit endpoint specialization.

## 5. Disjoint-clique obstruction, including its one-sided-class limit

Let `1/3<beta<2/3` and `k=2ceil(t^(3beta))`. Then k is even, `k~2t^(3beta)`, `k/t` tends to infinity and `k=o(t^2)`. The credited main component and the clique each have perfect matchings; hence `F=(t^3+t+k)/2` exactly. Their indices add, with clique index `k/2`, so the stated sharp limiting ratio remains correct.

Because `F^beta~t^(3beta)/2^beta`, main core degrees `t+1` are below this threshold, while clique degrees `k-1` and original hub degrees `t^3` exceed it eventually. This proves `h(F^beta)=t+k` and ratio limit `2^(1+beta)>1`. At `B_0=M_0F^(2/3)`, only the original t hubs exceed the threshold eventually; the moderate clique has been counted accurately.

For the specific original perfect matching described, the cutoff `D=2F^(1/3)` exceeds the main core degrees eventually but excludes both original hubs and clique vertices. It retains `(t^3-t)/2` mass and loses `t+k/2=o(F)`, exactly as stated. Thus qualitative near-full retention and a small old hub count coexist with failure of the desired lower ratio.

The source correctly excludes the example from `R<=K_*F^(2/3)`. The main component has leading deficit `O(t)`. Adding the clique increases R by `k/2`, whereas the increase in the concave leading expression is at most `O(k/t)`. Since `k/t` tends to infinity, the positive clique cost dominates both corrections and eventually makes the total R exceed the leading expression. This is not a counterexample to the quantitative conditional result or a proposed improved remainder.

## Disposition

PASS at the recorded hash. The finite structural bootstrap and all threshold ranges are justified; the qualitative obstruction has the stated strength and the required one-sided-class limitation. Rebuilding a paid ledger below B_0 would require separately controlling its new slack and surplus, and old credit cannot be spent twice. No new universal exponent, optimal threshold or literature novelty is certified. Source rehash and whitespace validation accompany handoff.
