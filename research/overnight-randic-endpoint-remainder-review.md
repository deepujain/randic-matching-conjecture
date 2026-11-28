# Independent audit of the uniform endpoint Randić remainder

Written 2026-11-28. **Verdict: PASS for the exact source below.** The finite cutoff schedule proves an absolute `O(F^(8/15))` error at the sharp leading coefficient. The number of stages can depend on `F` because both its additive forcing and multiplicative amplification are bounded uniformly. No mathematical correction is requested.

This is an independent symbolic audit, not formal verification, external human peer review, or a literature-priority assessment. The accepted finite ledger and tail bound remain dependencies. No optimal remainder or universal one-third error follows.

## Exact source and scope

Audited `overnight-randic-endpoint-remainder.md`, SHA-256:

`93338550c5f69dcabc70ab5dbb3cc2f96564c875ea06e7804b088976f77f5cf4`.

Read the complete source and reread its two stated finite inputs directly:

- `overnight-randic-remainder-frontier.md`, SHA-256 `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`.
- `overnight-randic-adaptive-remainder.md`, SHA-256 `aff0741e7d38bae24ad24df3d6407760e45e458dec0d9b3d19eff094eb97ab61`.

A concurrent reviewer reported a passing result during this audit; this verdict is based on the calculations below, rather than that verdict. No numerical search, diagnostic, literature query, core edit, compilation, commit, publication, contact or delegation was performed. Numerical usage **0 seconds**, queries **0**, seed none. Only this review and the separately assigned manuscript review refresh were written.

## Finite inputs and normalized estimates

The source restates the accepted slack and weighted tail correctly. In particular the slack is nonnegative for any retained feasible matching satisfying the original-degree support and positivity conditions. The tail bound counts retained matching mass and requires `M>=8T/f`. It does not restore previously removed matching edges or compare with an induced graph's index.

Within `R<=K_*F^(2/3)`, `m<=2R^2<=18F^(4/3)` is a valid coarsening. For `D=F^(1/3)s` and `B=F^(11/15)s^(-1/5)`, direct calculation gives

    eta=F^(-1/5)s^(3/5),
    delta<=36F^(-2/15)s^(2/5),
    sqrt(DB)=F^(8/15)s^(2/5).

For `A<=s<=F^(2/15)`, these imply exactly the source's uniform bounds `eta<=F^(-3/25)` and `delta<=36F^(-2/25)`. Also `D<B`, and its weaker bound `B>=F^(2/3)` holds on the stated large-F range.

The elementary product estimate is correct: each fractional power of a number in `[0,1]` is at least that number. Thus the leading-coefficient loss is at most `eta+delta+ell/F`, with no missing constant on the matching-mass term. The balanced identity `F^2/B^2=sqrt(DB)` is exact. The credit term is smaller since

    F^(2/3)eta/sqrt(DB)=F^(-1/15)s^(1/5)<=F^(-1/25)<=1.

Consequently the three coefficients are `3` for lost matching mass, `3+108+2=113` for the balanced scale, giving precisely

    E<=3ell F^(-1/3)+113F^(8/15)s^(2/5).

No qualitative stability rate is being used.

## Tail recurrence with actual cumulative loss

Matching feasibility yields `T<=W/2<=m`, so with `f>=F/2` the bound `T/f<=36F^(1/3)` holds. Also `Y<=3m<=54F^(4/3)`. Hence

    12Y^2/[(1-eta)f^2]<=12*54^2*8 F^(2/3)
                                    =279936F^(2/3).

Every next normalized cutoff at least `288` satisfies the exact tail hypothesis. Multiplying this coefficient by the two slack terms and dividing by `M=F^(1/3)s_next` yields `839808ell/s_next` and `31632768F^(13/15)s^(2/5)/s_next`. Both are bounded by the chosen `G=10^8` coefficients. Adding the old loss before normalizing proves the stated recurrence

    L_next<=(1+G/s_next)L+G s^(2/5)/s_next.

The factor multiplying `L` includes all previous losses. The high-degree initialization `ell_0<=2m/D_0<=36F^(13/15)` is valid by summing loads at original high-degree vertices. Deleting a matching edge with two such endpoints only overcounts it, which is harmless.

## Uniform control of a growing finite schedule

For `A=G^5` and `F>=A^15`, `s_0>=A^2`. Repeated square roots terminate after finitely many steps at `A<s_J<=A^2`, unless no intermediate step is needed. The appended final cutoff `A` strictly decreases as well. Every intermediate step has `s=s_next^2`, so its forcing term is `s_next^(-1/5)`.

Reading backward, intermediate normalized cutoffs are `s_J^(2^r)`. The inequality `2^r>=r+1` bounds their reciprocal sums by `1/(A-1)` and their forcing sum by `1/(G-1)`. The final step contributes `1/A` and at most `1/G`. Thus the source's bounds hold for the whole finite schedule and each prefix:

    sum 1/s_next<3/A,
    G sum s^(2/5)/s_next<3.

In particular their validity is independent of the number of stages. The recurrence product is at most `exp(3G/A)=exp(3/G^4)<3`; its initial and forcing terms therefore give `L<3(36+3)=117` for every prefix. There is no uncontrolled stage-dependent implicit constant.

The bootstrap is sound. Initially the counting loss is less than `F/2`. Assuming this before one step permits the tail calculation, and the uniform prefix estimate proves the stronger cumulative bound `ell_next<117F^(13/15)<F/2`. The last strict inequality follows from `F^(2/15)>=A^2>234`. Induction supplies every subsequent tail hypothesis. Uniform bounds `eta<G^(-9)` up to harmless equality at the displayed endpoint and `delta<=36G^(-6)` ensure both factors are below one-half. Every next cutoff exceeds `288`. No limiting infinite sequence of matching restrictions is taken.

## Final estimate and quantifiers

At `s=A`, the same finite slack estimate yields

    R>=K_*F^(2/3)
             -[351+113A^(2/5)]F^(8/15).

Here `3ell F^(-1/3)<351F^(8/15)`. The coefficient and degree exponents are correct, and the complement of the below-leading class already satisfies a stronger inequality. Thus the source proves its explicit estimate for `F>=A^15=10^600`, and an absolute endpoint big-O statement follows.

The explicit coefficient above is only asserted on that huge range. Extending to all `F` requires the separately mentioned enlargement; for example adding `3A^2` to the coefficient suffices on `0<F<A^15` by `R>=0` and `K_*<3`. This confirms the extension without pretending that the displayed large-F coefficient already covers it. The `F=0` case is immediate.

This result improves the accepted epsilon remainder to the exact exponent `8/15`, while the necessary known-family correction remains order `F^(1/3)`. It does not show that `8/15` is optimal or that the one-third scale suffices. Literature novelty remains outside this audit. Any manuscript integration requires a separate exact-artifact integration check.

## Disposition

PASS. The accepted finite inputs are used within their hypotheses; all losses are measured from the same original optimum; the growing finite stage count is controlled by explicit summable bounds; and the bootstrap, final natural-scale cutoff and universal absolute-constant conclusion are justified. Source rehash and report whitespace validation accompany the handoff.
