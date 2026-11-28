# Second independent audit of finite adaptive Randić iteration

Written 2026-11-28. **Verdict: PASS** for every fixed finite-stage exponent and the resulting fixed-epsilon corollary. No exact `O(F^(8/15))` conclusion follows, and the source explicitly avoids that claim. I found no mathematical gap in the audited artifact.

This is an independent symbolic audit, not formal verification, external human peer review, or a literature-priority assessment. No other review of this iterated source was used as evidence.

## Exact scope and sources

Audited source: `overnight-randic-iterated-remainder.md`, SHA-256

`d5d55c401a71b815cf7d726da3b0efd3b436116a3a14ddcb2282007b2f8ae092`.

The complete source was read and its hash checked directly. The unchanged finite inputs were also hash-checked:

- `overnight-randic-remainder-frontier.md`, SHA-256 `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`.
- `overnight-randic-adaptive-remainder.md`, SHA-256 `aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61`.

I previously read both complete input sources and independently reconstructed the finite debts and the matching-weight tail estimate in `overnight-randic-adaptive-remainder-second-review.md`. That audit, rather than the author's self-review, supports the fixed finite tail input; the new recurrence, cumulative loss and quantifiers are checked directly below.

The accepted statement under this verdict is: for each fixed nonnegative integer `k`, writing `a_k=(2/5)^k` and `r_k=(40-4a_k)/(75-12a_k)`,

    R>=[3/2^(1/3)]F^(2/3)-O_k(F^(r_k)).

For each fixed positive epsilon this implies the corresponding `O_epsilon(F^(8/15+epsilon))` error. Only this review file is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical processes, enumeration, source or core edits, publication, contacts, or delegation were used.

## 1. Finite inputs and positivity through a fixed schedule

The retained-surplus finite certificate and quantitative tail estimate apply to any retained feasible matching, supported on original endpoint degrees at most `D<B`. They require `f>0`, `delta<1`, and `eta<1`. With `Y=c+S`, the input proves `2T<=W<=Y` and hence `Y>0`; it does not require positive cross count. The input tail estimate is in retained matching mass and requires `M>=8T/f`.

Under the below-leading assumption `R<=K_*F^(2/3)`, where `K_*=3/2^(1/3)<3`, one fixes the absolute bounded-ratio constant at three. Thus `m=O(F^(4/3))`. Whenever `f~F`, the bounds `Y<=3m` and `T<=m` give

    Y^2/f^2=O(F^(2/3)),    T/f=O(F^(1/3)).

For a fixed finite schedule, these are uniform over graphs and over the chosen original optimum. The total loss will remain `o(F)`, so eventually `f>=F/2` at every stage. A single sufficiently large threshold may be chosen as the maximum of the finitely many required thresholds. This does not give any threshold uniform in an unbounded number of stages, and none is claimed.

## 2. Reconstruction of the transfer step

Suppose the cumulative original-optimum loss is `O(F^(r+1/3))`, with `8/15<r<=4/7`, and the support cutoff is `D=F^d`, `1/3<d<2/3`. Set `b=(4-d)/5`, `B=F^b`.

The range on `d` ensures both `b>2/3` and `d<b`. Consequently `delta=O(F^(4/3-2b))->0`, and `eta=F^((d-b)/2)->0`. The mass loss is `o(F)`, since `r+1/3<=19/21<1`. All finite factors are therefore bounded away from zero eventually.

The four error exponents in the finite slack are exactly:

    mass:       r,
    hub:        2-2b=(2+2d)/5,
    volume:     (d+b)/2=(2+2d)/5,
    credit:     2/3+(d-b)/2=4/15+3d/5.

The difference between the common hub/volume exponent and the credit exponent is `(2-3d)/15>0`. Fixed-power estimates at positive limiting factors therefore give

    E_slack=O(F^max(r,s(d))),    s(d)=(2+2d)/5.

This is uniform slack control under the below-leading hypothesis, not a quantitative assumption imported from qualitative sharp-sequence stability.

At an intermediate stage with `s(d)>=r`, choose `d_next=s(d)+1/3-r`. If `1/3<d_next<d`, then `M=F^(d_next)` eventually exceeds `8T/f` by a strict exponent gap, so the finite tail certificate applies. Its removed-mass exponent is

    s(d)+2/3-d_next=r+1/3.

The new cumulative loss is the old loss plus this tail loss. For finitely many stages, adding their graph-independent constants leaves `O_k(F^(r+1/3))`. No already deleted mass is restored, forgotten, or replaced by a tail estimate that only concerns the retained matching.

Every restriction uses the same original degree function. Since the next degree cutoff is smaller, the new matching is exactly the further restriction of the previous matching and of the original optimum. Rechoosing a hub partition changes no graph, no original degree, and no original Randić index.

At a final stage with `s(d)<=r`, the same finite certificate yields the required `O(F^r)` remainder with the accumulated mass budget. No final tail filtering or matching optimality in a modified graph is needed.

## 3. Exact recurrence and nested cutoffs

The initial cutoff `d_0=1-r` removes at most `2m/F^(d_0)` mass, whose exponent is `4/3-d_0=r+1/3`. The transfer rule becomes

    d_(j+1)=11/15-r+(2/5)d_j.

Its fixed point and explicit solution are

    d_*=11/9-5r/3,
    d_j=d_*+(2/5)^j(d_0-d_*),
    d_0-d_*=2(3r-1)/9>0.

Imposing the terminal condition `s(d_k)=r`, or `d_k=(5r-2)/2`, yields after clearing denominators

    75r-40=4(2/5)^k(3r-1),
    r=(40-4a_k)/(75-12a_k).

These identities reconstruct the source's formula independently. For finite `k`, `0<a_k<=1`, and its denominator is positive. The resulting exponent lies in `(8/15,4/7]`. In particular `d_k>1/3` and `d_0<2/3`.

For `k>0`, the cutoff sequence strictly decreases because its positive difference from `d_*` is multiplied by `2/5`. Thus all the finitely many cutoffs lie strictly between one-third and two-thirds, and each intermediate next cutoff is strictly smaller than the preceding one. For `j<k`, `d_j>d_k` implies `s(d_j)>r`, exactly the needed intermediate-stage condition. At `j=k` equality gives the terminal certificate. For `k=0` there are no tail stages; the single initial restriction and final certificate directly apply.

The minimum exponent gap above one-third is positive for each fixed `k`, so the tail condition is eventually valid at every intermediate stage. Its eventual threshold can depend on `k`; permitting that dependence is essential.

## 4. Concrete stages and error arithmetic

Direct substitution gives `r_0=4/7`, `r_1=64/117`, `r_2=328/609`, and `r_3=552/1031`. For the displayed `k=2` schedule, I checked:

    (d_0,d_1,d_2)=(281,231,211)/609,
    (b_0,b_1,b_2)=(431,441,445)/609,
    (s_0,s_1,s_2)=(356,336,328)/609.

The initial mass exponent is `(812-281)/609=531/609`. The two additional losses have exponents `(356+406-231)/609` and `(336+406-211)/609`, both `531/609=r+1/3`. The smallest cutoff exponent `211/609` is strictly larger than `203/609=1/3`. Thus no stage is silently placed at the limiting cutoff where the tail condition would require a new constant argument.

The `k=1` schedule recovers the two-stage adaptive source, and `k=0` recovers `D=F^(3/7)`, `B=F^(5/7)`. These consistency checks agree with the directly derived recurrence; they are not substituted for its proof.

## 5. Fixed epsilon and the prohibited limiting inference

Subtraction from the limiting exponent gives exactly

    r_k-8/15=4a_k/[5(25-4a_k)]>0.

Because `a_k<=1`, this difference is at most `4a_k/105`. Thus, for each fixed positive epsilon, a finite `k` can first be chosen with `4a_k/105<=epsilon`. The fixed-stage theorem then gives an `O(F^(r_k))` error, which is at most an `O(F^(8/15+epsilon))` error for `F>=1`. Its constant and sufficient threshold can depend on epsilon through the chosen finite `k`.

This is the correct quantifier order. The proof does not bound stage constants uniformly, choose `k=k(F)`, form an infinite matching restriction, establish a logarithmic endpoint estimate, or obtain `O(F^(8/15))`. The explicit warnings in the source accurately delimit what follows.

Graphs above the leading expression already satisfy every claimed lower bound. The below-leading estimates have graph-independent constants at each fixed finite stage. Hence the final statements are universal asymptotic assertions, not assertions confined to a selected sharp sequence. The same reasoning as in the finite adaptive source can absorb a bounded positive-`F` interval by increasing the error constant; `F=0` is immediate.

The stated scheme limitation is also correctly scoped: its separately bounded terminal geometric costs minimize to `(2+2d)/5`, and its present tail guarantee uses `d>1/3`, so finite such stages stay above eight-fifteenths. This is not a graph lower bound on the possible true remainder and does not exclude a different ledger or tail argument.

## Disposition

No blocking correction is requested. Finite-stage recurrence, cumulative original mass loss, nested positive thresholds, `k`-dependent constants, the explicit schedules and the fixed-epsilon corollary all pass independent reconstruction at the exact source hash. No optimal remainder, exact eight-fifteenths bound, literature novelty, full classification, or external human review follows from this verdict.

Only this audit is delivered. Numerical/search diagnostic usage **0 seconds**, literature queries **0**.
