# Independent audit: finite iteration of the adaptive Randić remainder

Written 2026-11-28. **PASS at the exact source hash below.** The finite transfer step, accumulated original matching-mass budget, recurrence solution, concrete schedules, and fixed-epsilon conclusion reconstruct without correction.

Reviewed source:

    research/overnight-randic-iterated-remainder.md
    SHA-256 d5d55c401a71b815cf7d726da3b0efd3b436116a3a14ddcb2282007b2f8ae092

Accepted scopes at this hash:

    R>=[3/2^(1/3)]F^(2/3)-O_k(F^(r_k)),
    r_k=[40-4(2/5)^k]/[75-12(2/5)^k]

for every fixed nonnegative integer `k`; consequently, for every fixed positive epsilon,

    R>=[3/2^(1/3)]F^(2/3)
                      -O_epsilon(F^(8/15+epsilon)).

The endpoint `O(F^(8/15))` is not established, and no such claim is accepted by this review.

## Scope and accepted finite inputs

Only this review is written. The source and shared core are unchanged. No numerical processes, searches, literature queries, scripts, compilation, publication, or new delegates were performed. Numerical/search usage **0 seconds**, queries **0**, seed none. The configured project adapter is absent; no replacement instructions are created. Parent integration/publication remain separate.

The source's retained-surplus input `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f` and adaptive debt/tail input `aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61` have both now passed my separate exact-source audits. Their conditional status when the iterative branch began is not a remaining mathematical dependency in this review. The additional finite iteration and its uniformity are checked below independently.

## 1. One finite transfer step

The accepted finite facts are the nonnegative slack and weighted tail bound

    E_slack>=0,
    tail(M)<=12 E_slack Y^2/[(1-eta)f^2M]

when `M>=8T/f`. They apply to any retained feasible matching on the stated original low-degree set. The bound `Y<=3m`, together with `m=O(F^(4/3))` and `f~F`, gives `Y^2/f^2=O(F^(2/3))` and `T/f=O(F^(1/3))` without using qualitative concentration.

Fix `8/15<r<=4/7` and a retained restriction with total original mass loss `O(F^(r+1/3))`, supported at threshold `D=F^d`, `1/3<d<2/3`. Because `r+1/3<1`, this mass is asymptotic to `F`.

Choosing `b=(4-d)/5` gives `D<B=F^b`, `b>2/3`, and uniformly positive ledger factors for sufficiently large `F`. The error exponents are exactly

    mass: r,
    hub: 2-2b=(2+2d)/5,
    volume: (d+b)/2=(2+2d)/5,
    relative credit: 2/3+(d-b)/2=4/15+3d/5.

The difference between the common hub/volume exponent and the relative-credit exponent is `(2-3d)/15>0`. Thus, under `R<=K_*F^(2/3)`, the slack has the asserted upper bound `O(F^max(r,s(d)))`, where `s(d)=(2+2d)/5`.

At an intermediate stage `s(d)>=r`, the chosen next threshold exponent

    d_next=s(d)+1/3-r

makes the additional tail exponent exactly

    s(d)+2/3-d_next=r+1/3.

If `1/3<d_next<d`, the threshold is both nested and eventually at least `8T/f`. All degree comparisons remain in the original graph. The previous original mass loss is added to this new loss; it is not reset, and no mass is restored by repartitioning the hubs. A fixed finite number of such terms remains `O_k(F^(r+1/3))`.

At a final stage with `s(d)<=r`, the closed finite certificate yields error `O(F^r)`, including the accumulated mass loss. This transfer step passes in its stated finite and conditional-threshold scope.

## 2. Recurrence and threshold order

The initial threshold `d_0=1-r` gives counting loss `2m/F^(d_0)=O(F^(r+1/3))`, matching the shared budget. The subsequent affine recurrence is

    d_(j+1)=(2/5)d_j+11/15-r.

Its fixed point and solution are

    d_*=11/9-5r/3,
    d_j=d_*+(2/5)^j(d_0-d_*),
    d_0-d_*=2(3r-1)/9>0.

Imposing the final equality `s(d_k)=r`, or `d_k=(5r-2)/2`, gives exactly

    75r-40=4(2/5)^k(3r-1),
    r=r_k=[40-4(2/5)^k]/[75-12(2/5)^k].

For finite `k`, `8/15<r_k<=4/7`. Therefore the final threshold is strictly above `1/3`, the initial threshold is below `2/3`, and the sequence decreases from the initial to the final threshold. For each intermediate `j<k`, `s(d_j)>r_k`, so that the transfer step uses precisely the exponent asserted above. Every needed tail threshold has a positive exponent gap above `1/3`; hence each is eventually at least `8T_j/f_j` with a threshold depending only on the fixed schedule, not on the graph.

This proves the finite induction. The constants may grow with `k`; uniformity is only over graphs and original optimal matchings for each fixed `k`, as the source states.

## 3. Concrete schedules and mass losses

The closed formula gives `r_0=4/7`, `r_1=64/117`, `r_2=328/609`, and `r_3=552/1031`, as displayed. The first two reproduce the accepted one-stage and two-stage constructions.

For `k=2`, the source's threshold and hub exponents satisfy the recurrence exactly:

    d=(281,231,211)/609,
    b=(431,441,445)/609,
    s=(356,336,328)/609.

The shared lost-mass exponent is `328/609+1/3=531/609`. Its initial count is `(812-281)/609`, and its two additional tails are `(356+406-231)/609` and `(336+406-211)/609`. All three are `531/609`. Thus the example explicitly retains all mass lost from the original optimum, rather than just the newest tail. The smallest endpoint exponent `211/609` exceeds `203/609=1/3`. The strict improvement over `64/117` also holds by the stated cross multiplication.

## 4. Fixed-epsilon limit and exact limitation

Algebra gives

    r_k-8/15=4(2/5)^k/[5(25-4(2/5)^k)]>0.

The gap decreases to zero and is at most `4(2/5)^k/105`. For each fixed positive epsilon, choosing one finite `k` with that upper bound at most epsilon gives `r_k<=8/15+epsilon`. Applying the already proved fixed-`k` theorem then establishes the claimed `O_epsilon` estimate. The order of quantifiers is correct.

Neither a constant nor a sufficient `F` threshold uniform in `k` is proved. Therefore the source correctly refuses to pass from these estimates to exact `O(F^(8/15))`, an `F`-dependent infinite schedule, or a logarithmic endpoint correction.

The final discussion is appropriately limited to the displayed scheme: balancing the separate hub and volume powers gives `s(d)=(2+2d)/5`, which exceeds `8/15` for its fixed unit-power thresholds `d>1/3`. This is not a graph-theoretic lower bound or a claim that another ledger, constants, or argument cannot do better. No additional endpoint theorem is inferred from that discussion.

## Disposition

**PASS**, no blocking source changes requested. The finite-stage recurrence and all original-mass accounting are valid, and the uniform fixed-epsilon conclusion follows. Exact endpoint `8/15`, a universal one-third remainder, optimality, zero-error coefficient, classification, and novelty remain unproved and outside this audit. Numerical/search usage remains **0 seconds**, literature queries **0**.
