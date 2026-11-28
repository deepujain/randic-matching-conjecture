# Independent audit of the manuscript's quantitative Randić integration

Written 2026-11-28. **Verdict: PASS for the new quantitative Randić subsection and its abstract statement at the exact manuscript hash below.** The compressed proof preserves the accepted finite ledger, debt, tail and finite-iteration argument. No blocking mathematical correction is requested.

This is an independent symbolic integration audit, not formal verification, external human peer review, or a literature-priority assessment. It does not certify the separately assigned harmonic manuscript proof or every other manuscript section.

## Exact artifact and boundaries

Audited `manuscript.tex`, SHA-256:

`cb3833634b3c5ae272e3ad06b93fbf405155362a9ec6bd3cceb56813ba9b4abb`.

The original mathematical audit covered hash `aba10d2845619290e2e353e70c0bc3e7f25ef335d7b734105166d3ebc0ec8acd`. The final hash above was checked during the typography refresh. The two newly displayed formulas preserve exactly the lost-mass expression and harmonic averaging definition; the third stated change is a page break before the bibliography. The separately assigned harmonic reviewer independently verified an exact reversal of these three formatting changes to the original hash. This refresh relies on that exact-diff receipt for the global formatting-only boundary and on my direct checks for the quantitative formula; it does not expand this mathematical audit to the harmonic proof or PDF rendering. The audit covers the abstract's epsilon remainder statement, the subsection **Quantitative debt and finite adaptive iteration** and Theorem `quantR`, and the ensuing necessary one-third-scale example. The preceding direct sharp-coefficient proof was read to check notation and the local payment inputs that the new subsection reuses.

Before receiving the stable manuscript, I reread the three complete accepted input sources:

- `overnight-randic-remainder-frontier.md`, SHA-256 `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`.
- `overnight-randic-adaptive-remainder.md`, SHA-256 `aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61`.
- `overnight-randic-iterated-remainder.md`, SHA-256 `d5d55c401a71b815cf7d726da3b0efd3b436116a3a14ddcb2282007b2f8ae092`.

Their finite arguments were compared directly with the manuscript; no candidate endpoint result was substituted. Only this audit file is written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, source or core edit, publication, contacts, or delegation was performed. Compilation was not rerun as part of this mathematical audit.

## 1. Relative credit and positive unused surplus survive compression

The preceding manuscript proof defines the original-degree hub/nonhub partition, original cross contribution, retained used contribution `U`, nonhub unused contribution, and the finer cross-inflation factor before weakening it to one-half. The new subsection's endpoint exception identity follows by summing matching loads over retained edges:

    epsilon_0=sum_e[z_e/sqrt(d_ud_v)]
                         (sqrt(d_u)+sqrt(d_v))/(2sqrt(B)).

Because retained endpoint degrees are at most `D`, its bound `epsilon_0<=sqrt(D/B)U` is correct. No matching coefficients have been counted in both the used term and unused payment.

Subtracting the preceding fine inflation bound from the unused endpoint baseline indeed leaves

    Z=sum_v q_v^2/[2sqrt(Bd_v)(sqrt(d_v)+sqrt(c_v))^2].

It is nonnegative and at least `sum q_v^2/d_v^(3/2)/(8sqrt(B))`. At `c_v=0` the actual cross inflation is zero, and the displayed expression becomes the appropriate full internal endpoint baseline; isolates remain excluded as specified. Thus the manuscript's `R>=A_0U+kappa sqrt(c)+Z` matches the accepted ledger in both scope and constants.

The compressed loaded-volume argument also checks: `2T<=W`, loaded cross incidences are at most `c`, so `W<=c+S_0=Y`; and `Y<=3m` follows from `S_0<=W<=2m` and `c<=m`. Cauchy with `ell_v^2<=ell_v` and `d_v<=D` gives exactly `S_0^2<=8L_0ZW<=8L_0ZY`. All sums with degree denominators concern positive-degree vertices, following the subsection's standing convention.

Square completion after `sqrt(Y)-sqrt(c)<=S_0/sqrt(Y)` has center `4kappa L_0` and constant `2kappa^2L_0`, as displayed. The finite scalar minimum uses `U>=f^2/T>=2f^2/Y`, justified by the already stated inequalities. This yields equation `surplusR` without requiring positive cross-edge count. Positive retained mass does ensure `T,W,Y>0`; the required `delta<1` and `D<B` are explicitly stated.

## 2. Quantitative debts and tail coefficient

The manuscript retains `g=U-f^2/T>=0` and `J=W-2T>=0`. Since `2T<=Y-J` and `T>0`, the implicit domain `0<=J<Y` is valid. Its reciprocal bound

    U>=g+2f^2/Y+2f^2J/Y^2

has the correct direction. Subtracting only the common scalar minimum from the square-completed bound leaves all additional terms nonnegative. Hence the displayed slack bound `E_0>=A_0g+2A_0f^2J/Y^2` is justified without a near-equality hypothesis.

The two exact weighted identities agree with the source: the endpoint square-root degree difference sums to `J`, and the inverse-weighted geometric-degree deviation sums to `T^2g/f^2`. With `M>=8mu`, the manuscript's two cases force respectively at least `M/16` in the deviation or greater than `M/2` in the endpoint-difference term. Multiplying the resulting pointwise bound by matching weights and summing therefore gives its aggregate tail estimate.

The coefficient twelve is preserved: `J<=E_0Y^2/(2A_0f^2)` and `T^2g/f^2<=E_0Y^2/(4A_0f^2)`, so the coefficient sixteen becomes `16*(1/2+1/4)=12`. The text explicitly identifies the result as matching mass, not an exceptional edge count. No polynomial rate is inferred from qualitative stability.

## 3. Finite adaptive induction and the original mass budget

The manuscript correctly restricts to `R<=K_*F^(2/3)`; the complementary class already exceeds the leading expression. Thus `m=O(F^(4/3))` has an absolute constant, and for retained `f~F` the two ratios used by the tail argument have the required uniform scales.

For `D=F^d`, `B=F^((4-d)/5)`, `1/3<d<2/3`, the four listed slack exponents are precisely the source's mass, hub, additive-volume and relative-credit exponents. The credit exponent is no larger than `s(d)=(2+2d)/5`. All positivity factors tend to one at fixed exponents, with sufficiently large thresholds allowed to depend on the finite schedule.

When an intermediate threshold `d'=s(d)+1/3-r` lies in `(1/3,d)`, `F^(d')>=8T/f` eventually follows by its strict power advantage over one-third. The new tail loss exponent is `s(d)+2/3-d'=r+1/3`. The manuscript explicitly adds this to the mass already removed from the same original optimum. Its phrase “a fixed finite number” is essential and accurately retains dependence of constants on the number of stages. All restrictions remain in original degrees, while hub repartitioning leaves the graph and its index unchanged.

The initial cutoff `d_0=1-r` has counting loss exponent `4/3-d_0=r+1/3`. The recurrence and its solution match the accepted source:

    d_(j+1)=11/15-r+(2/5)d_j,
    d_*=11/9-5r/3,
    d_j=d_*+(2/5)^j(d_0-d_*).

The terminal condition `s(d_k)=r` yields exactly the manuscript's `r_k`. Its compressed assertion that the thresholds are nested and lie in `(1/3,2/3)` is supported: `d_0-d_*=2(3r-1)/9>0`, `d_k=(5r-2)/2>1/3`, and positive differences contract by `2/5`. For intermediate stages `s(d_j)>r_k`; for `k=0` initialization is final. Thus the compressed proof has not removed a necessary nesting or tail condition.

## 4. Abstract, quantifiers and the one-third obstruction

Theorem `quantR` states the epsilon bound with an epsilon-dependent constant for every fixed positive epsilon and separately states each finite-`k` exponent. Its exact difference formula

    r_k-8/15=4(2/5)^k/[5(25-4(2/5)^k)]

is correct. First choosing one finite `k` for a fixed epsilon, then taking sufficiently large `F`, proves the announced epsilon theorem. The proof explicitly warns that constants need not be uniform in `k`, so the exact eight-fifteenths endpoint does not follow. This same epsilon is retained in the abstract; no accidental endpoint promotion appears in the inspected manuscript.

The theorem's all-finite-graph wording is justified by enlarging the constant over a bounded positive-`F` interval, using `R>=0`; `F=0` is treated separately. This does not require bounding original graph order or evaluating finitely many graphs.

The following family statement is also consistent with the source and the earlier exact family formula in the manuscript. For the single-sided matched `K_(t^3,t)` family,

    R=(3/2)t^2-t+7/8+O(1/t),
    K_*F^(2/3)=(3/2)t^2+1+O(1/t^2).

Their difference is `t+1/8+O(1/t)~(2F)^(1/3)`. Thus a universal error smaller than order one-third is indeed impossible, while sufficiency at that scale remains open. The manuscript makes exactly that distinction.

## Disposition

No correction is requested within this audit's assigned boundary. The new compressed proof retains the finite ledger, weighted debts, quantitative tail, complete original mass bookkeeping, finite recurrence and required epsilon quantifier. The abstract describes the accepted strength accurately. The result should not be described as an exact eight-fifteenths bound, an optimal remainder exponent, or external peer review.

This verdict applies only to the recorded manuscript hash. The separately integrated harmonic theorem, literature novelty, PDF rendering and publication state are outside this mathematical integration audit. Only this review is delivered; numerical/search diagnostic usage **0 seconds**, literature queries **0**.
