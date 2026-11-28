# Second independent audit of the adaptive Randić remainder

Written 2026-11-28. **Verdict: PASS** for the finite debt and tail estimates and the stated uniform remainder

    R >= [3/2^(1/3)]F^(2/3)-O(F^(64/117)).

I found no mathematical gap in the exact source below. This is an independent symbolic audit, not formal verification, external human peer review, or a novelty assessment. No verdict from another audit of this adaptive source was used as evidence.

## Exact sources and scope

Audited source: `overnight-randic-adaptive-remainder.md`, SHA-256

`aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61`.

Its retained-surplus input `overnight-randic-remainder-frontier.md` has SHA-256 `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`. Both hashes were checked directly, and both complete sources were read. The earlier paid original-degree and relative-credit input is the fixed source `overnight-randic-sharp-stability.md`, SHA-256 `64fe0173a8e7e8ee8d1ac1e1b79f32c0f8c7fe735e16924a1ce475f04cd235bd`.

Only this audit file is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, enumeration, source or core edit, publication, contact, or delegation was used. The plan was to reconstruct the retained debts, test the finite weighted tail estimate, track every loss from the original optimum, and check uniform quantifiers rather than rely on qualitative stability.

## 1. The retained ledger supports the stronger debt inequality

With the source's notation, `1<=D<B`, retained matching mass `f>0`, `delta<1`, `eta=sqrt(D/B)<1`, `A=1-eta>0`, and `kappa=sqrt(1-delta)>0`. Its variables satisfy

    R>=A U+kappa sqrt(c)+Z,
    Z>=S^2/[8L_0(c+S)],
    2T<=W<=Y=c+S,
    L_0=sqrt(DB)>0.

I checked the input's extra unused credit directly. The original endpoint ledger minus the finer cross inflation leaves exactly a nonnegative term bounded below by `sum q_v^2/[8sqrt(B)d_v^(3/2)]`. It includes vertices of zero cross degree: there `d_v=q_v` and the unweakened expression equals the full unused endpoint baseline before subtracting matching load. The loaded-volume Cauchy step uses `ell_v^2<=ell_v` and `d_v<=D` only at loaded vertices. Thus its division by `W>0`, followed by replacement with the larger `Y`, has the stated direction. Cross count zero is allowed.

Since `sqrt(Y)-sqrt(c)=S/[sqrt(Y)+sqrt(c)]<=S/sqrt(Y)`, putting `t=S/sqrt(Y)` and completing the scalar square gives

    R+2kappa^2L_0
      >=A U+kappa sqrt(Y)+(t-4kappa L_0)^2/(8L_0).

The coefficient `2kappa^2L_0` and the square's center `4kappa L_0` are exact. Every term retained on the right is nonnegative except none: `U` and the square and square root are all nonnegative.

Now `g=U-f^2/T>=0` is valid by weighted Cauchy. Also `J=W-2T>=0`, and `2T<=Y-J` with `T>0` implies `0<=J<Y`. Thus

    U=g+f^2/T
       >=g+2f^2/(Y-J)
       >=g+2f^2/Y+2f^2J/Y^2.

The reciprocal expansion follows by subtracting the right side; its residual is nonnegative for `0<=J<Y`. Minimizing `2Af^2/Y+kappa sqrt(Y)` over `Y>0` gives exactly `K_*A^(1/3)kappa^(2/3)f^(2/3)`, with `K_*=3/2^(1/3)`. The source's finite slack therefore obeys

    E_slack>=A g+2Af^2J/Y^2>=0.

No near-sharpness assumption or unproved equality case enters this finite debt bound. The unused credit is not also counted as used matching mass.

## 2. Exact identities and the weighted endpoint-tail bound

For `mu=T/f`, `a_e=sqrt(d_ud_v)`, and `b_e=(sqrt(d_u)-sqrt(d_v))^2`, direct summation yields

    sum_e z_e b_e=W-2T=J,
    sum_e z_e(a_e-mu)^2/a_e
       =T-2mu f+mu^2U
       =T^2g/f^2.

All geometric degree products are positive on retained edges. These are matching-weight identities, not unweighted counts or moments over all edges.

For `M>=8mu`, an edge with an endpoint degree greater than `M` has either `a_e>=M/4` or `a_e<M/4`. In the first case `a_e>=2mu`, so `(a_e-mu)^2/a_e>=a_e/4>=M/16`. In the second, `b_e=d_u+d_v-2a_e>M/2`. Therefore the pointwise indicator inequality with coefficient `16/M` is valid in both cases, including equality at the split point.

After multiplying by `z_e`, the tail mass is at most

    (16/M)[J+T^2g/f^2].

The debt bounds imply separately

    J<=E_slack Y^2/(2Af^2),
    T^2g/f^2<=E_slack Y^2/(4Af^2),

where the latter uses `T<=Y/2`. Their sum is at most three-quarters of `E_slack Y^2/(Af^2)`, giving exactly the source's coefficient **12** in its finite tail certificate. No correlation or equality assumption is needed.

## 3. First-stage estimates and uniform slack

It is legitimate to restrict the proof to `R<=K_*F^(2/3)`: the complementary class already satisfies the desired lower bound with zero error. In this class one may fix `C=3>K_*`, giving absolute constants in `m=O(F^(4/3))`.

For `D_0=F^(53/117)`, the original high-degree vertex count bounds first-stage lost matching mass by

    2m/D_0=O(F^((156-53)/117))=O(F^(103/117)).

It is `o(F)`, so `f_0~F`. With `B_0=F^(83/117)`, direct substitution gives

    eta_0=F^(-15/117),
    delta_0=O(F^(-10/117)),
    L_0=F^(68/117).

Both required factors are bounded away from zero for sufficiently large `F`. The definition of the nonnegative slack, together with the below-leading assumption, gives an upper bound by a constant times

    F^(2/3)[(F-f_0)/F+eta_0+delta_0]+L_0.

The three product exponents are respectively `64/117`, `63/117`, and `68/117`; the additive term has exponent `68/117`. Thus `E_slack,0=O(F^(68/117))` follows uniformly. It is an upper bound on a proved nonnegative quantity, so no cancellation between signed errors has been presumed.

The inequalities `S_0<=W_0<=2m` and `c_0<=m` give `Y_0<=3m=O(F^(4/3))`. Also `T_0<=m` and `f_0~F` give `mu_0=O(F^(1/3))` with absolute constants. Since `D_1=F^(43/117)` exceeds `F^(39/117)` by a strict power, `D_1>=8mu_0` holds at a sufficiently large absolute threshold. This explicitly justifies invoking the finite tail estimate.

Its exponent is

    68/117 + 2*(156/117) - 2 - 43/117
       =103/117.

This independently confirms the first-stage retained mass above the second cutoff is `O(F^(103/117))`. The improvement is obtained from the quantitative debt, not from an assumed rate in qualitative endpoint concentration.

## 4. The second restriction preserves the original mass budget

Because `D_1<D_0`, restricting the first matching further to endpoint degrees at most `D_1` produces exactly the restriction of the same original optimum to that cutoff. Hence

    F-f_1=(F-f_0)+(f_0-f_1)=O(F^(103/117)).

Both losses are present. In particular the proof does not incorrectly replace the original optimum's full high-degree tail by a bound applying only to its first restriction.

Using `B_1=F^(85/117)`, we have `D_1<B_1`, and the new matching is supported on the second partition's nonhub side. Its factors are

    eta_1=F^(-21/117),
    delta_1=O(F^(-14/117)),
    sqrt(D_1B_1)=F^(64/117).

The retained-surplus finite certificate is applicable to any feasible retained matching, so changing the hub partition requires no preservation or optimality assertion for an induced graph. The original graph, original degrees and original `R` stay fixed.

In the resulting closed certificate the mass relative error is `O(F^(-14/117))`. Multiplying by `F^(78/117)` gives `64/117`; the hub factor gives the same exponent, and the additive volume cost is already `64/117`. The relative-credit term gives the smaller exponent `57/117`. Fixed-power bounds at uniformly positive arguments therefore give the announced `O(F^(64/117))` remainder.

## 5. Quantifiers and exact limits

Every implicit constant can be absolute: the proof fixed `C=3`, and the below-leading class provides a uniform bound on its slack. Each degree-threshold comparison becomes valid above a fixed absolute `F` threshold. Above-leading graphs satisfy the target immediately. This establishes the claimed universal asymptotic error form without assuming all graphs form a sharp sequence.

A bounded interval of positive `F` can also be covered by enlarging the error constant, using only `R>=0`; the edgeless case `F=0` is separate and immediate. No claim that the sharp leading expression holds without an error is supported or made.

The exponent is strictly below `4/7`, since `64*7=448<468=4*117`, and remains above `1/3=39/117`. The proof does not obtain the necessary one-third scale or prove that further adaptive stages work. It correctly treats those as additional questions.

## Disposition

No blocking correction is requested. The retained-slack argument, weighted tail certificate, two restrictions of one original optimum, all positivity requirements, exponent calculations and uniform below-leading dichotomy pass independent reconstruction at the exact adaptive-source hash. The retained-surplus dependency has also been checked at the required level here and was separately audited by the other reviewer. Promotion remains the integrator's responsibility; literature novelty, optimal exponent, full classification and external human review remain outside this verdict.

Only this review is delivered. Numerical/search diagnostic usage **0 seconds**, literature queries **0**.
