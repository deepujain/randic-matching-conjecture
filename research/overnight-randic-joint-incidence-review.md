# Independent audit of the finite joint-incidence lemmas

Written 2026-11-28. **Verdict: PASS at the exact artifact below.** The paid actual-cross-index ledger, simultaneous unloaded-volume debt, finite loaded-column rounding, count of all threshold hubs, and explicit `M_0=10^8` absorption reconstruct correctly. No mathematical correction is requested.

This is a symbolic audit, not formal verification, external human peer review or literature-priority assessment. It accepts the conditional finite lemmas at their stated hypotheses. It does not promote a new universal remainder exponent; manufacturing the required retained matching and maintaining its total original mass loss through a complete schedule remain separate work.

## Artifact and inputs

Audited `overnight-randic-joint-incidence.md`, SHA-256:

`65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17`.

Read the complete source. The paid ledger and surplus inputs were read directly in preceding assigned audits, at hashes `0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a` and `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f`. For this audit I also reread the finite rectangle projection and rounding proof directly, source SHA-256 `dcbbd6548eb74870721965f505653522caee5bbcbcac1179d7bf5de7d331e359`. The qualitative side-size result is not used as a quantitative input.

Only this review was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, source/core edit, compilation, publication, commit, contact or delegation was performed.

## 1. Paid actual-index ledger and simultaneous debts

Original degrees give `W=C_load+S` exactly. Since `Y=c+S`, the definitions `J=W-2T` and `K=c-C_load` yield `2T=Y-(J+K)`. Matching loads lie in `[0,1]`, so `K>=0`; `T>0` implies `J+K<Y`.

The original paid endpoint comparison permits retaining the full auxiliary bipartite index: the modified cross contribution is at least `kappa R_B`, while unused internal credit pays the denominator increase except for the retained matching exception at most `eta U`. Thus `R>=A_0U+kappa R_B+Z` follows before dropping original nonnegative hub-internal contributions. This is stronger than substituting `R_B>=sqrt(c)`, and does not transfer any matching to the auxiliary graph.

Splitting off `kappa(R_B-sqrt(c))`, performing the previous square completion and using the exact denominator `Y-(J+K)` gives the displayed simultaneous bound. The Cauchy debt, both volume debts, cross-index excess, scalar-minimum gap and completed square are all nonnegative. Consequently the two separate consequences in (4) follow without spending a single debt twice: each is merely a bound by the same total nonnegative slack. Their later sum legitimately bounds the sum of the corresponding error allowances.

## 2. Finite spectral error and loaded-column restriction

For `c>0`, `R_B>=c/sigma` implies `sigma^2>=c^2/R_B^2`. Therefore

    c-sigma^2<=c[1-c/R_B^2]
       <=2sqrt(c)(R_B-sqrt(c))<=2sqrt(c)E_0/kappa.

The middle inequality is valid because `R_B>=sqrt(c)` and `1-(1+t)^(-2)<=2t` for `t>=0`. The accepted finite rounding proof produces a nonempty rectangle with integer symmetric-difference error at most four times this gap.

Loads vanish off the original low-degree set `L`. Thus the number of actual cross edges entering `N minus L` is at most

    K=sum_(v in N)(1-ell_v)d_H(v).

When rectangle columns outside `L` are removed, their original edges can become errors and their original nonedges cease being errors. The increase is at most the count of original edges there, bounded by `K`; this proves (6). It does not need a lower bound on loads inside `L` or treat rectangle entries as actual edges. If the new rectangle were empty, its error would be `c`, so `epsilon<c` guarantees its nonemptiness.

## 3. Degree cap, row count and actual normalization

For the restricted rectangle, `ij>=c-epsilon` follows from its total symmetric-difference count. Each of its `j` loaded columns has at most `D` actual cross neighbors. When `i>D`, its missing entries contribute at least `(i-D)j` errors. Dividing by `ij` and rearranging yields

    i<=D(c-epsilon)/(c-2epsilon)

for `epsilon<c/2`. If `i<=D`, the same conclusion is immediate. In particular `epsilon<=c/3` implies `i<=2D`.

A threshold hub has `a_u=d_u-p_u>B-h+1`, since `d_u>B` and `p_u<=h-1`. Every original cross edge in a row outside `I` is an error, so the number of such rows is at most `epsilon/(B-h+1)` whenever that denominator is positive. With `h<=B/2`, this proves `h<=2D+2epsilon/B`. All hubs are counted; no outside rows, internal degrees or threshold-volume costs have been discarded without payment. Possible zero-cross rows are excluded by this same positive threshold bound.

Rowwise, `X_tilde` is the `R_B` row multiplied by `sqrt(a_u/d_u)`. Since `p_u/d_u<=h/B<1`, its nonnegative loss is at most `(h/B)` times that row's contribution, using `sqrt(1-t)>=1-t`. Summation and the improved hub count give equation (10). The source does not assert that hub-internal edges pay this loss for free.

The conditional old-scale corollary is arithmetically consistent: `epsilon=O(F^(6/5))`, `epsilon/B=O(F^(7/15))`, hence `h=O(F^(7/15))`; multiplying `h/B=O(F^(-4/15))` by `R_B=O(F^(2/3))` gives normalization loss `O(F^(2/5))`. Its listed scale hypotheses are essential and are not consequences of qualitative rectangle stability alone.

## 4. Explicit specialization: positivity before rounding

Under (11), `f>=F/2`, `m<=18F^(4/3)` and `Y<=54F^(4/3)`. Since `U<=R`, weighted Cauchy gives `T>=f^2/R`, hence `Y>=F^(4/3)/6`.

The elementary degree count gives `delta<=36/M_0^2<1/2` independently of the new rectangle. Also

    eta<=M_0^(-1/2)F^(-1/12)<=M_0^(-3),
    L_0<=sqrt(M_0)F^(7/12).

Thus the paid ledger already has positive factors bounded as required, and supplies `Z<=R`. The finite surplus estimate then gives

    S^2<=8L_0ZY<=1296sqrt(M_0)F^(31/12),
    S<=36M_0^(1/4)F^(31/24).

Because `F>=M_0^30`, `F^(1/24)>=M_0^(5/4)>=432M_0^(1/4)`. Therefore `S<=F^(4/3)/12` and `c=Y-S>=F^(4/3)/12>0`. This proves the cross-positivity hypothesis before using a singular value or a reciprocal cross index. The upper bound `c<=m<=18F^(4/3)` is immediate.

## 5. Explicit smallness before the improved hub bound

In (6), the coefficient `8sqrt(c)/kappa` is at most `48F^(2/3)`. The other coefficient is at most `11664F^(2/3)`: use `Y<=54F^(4/3)`, `A_0>=1/2`, and `f>=F/2`. Their sum is exactly `C_inc=11712`.

The initial coarse slack estimate uses only the previously available degree count. Its four relative contributions are bounded by

    3/M_0^2,  3/M_0^3,  108/M_0^2,  2/M_0^2.

Their sum is at most `114/M_0^2`. Hence `epsilon/c<=12C_inc*114/M_0^2<1/3`; the displayed rational comparison `4104C_inc<M_0^2` suffices exactly. Coarse counting also gives `h/B<1/2`. These smallness facts precede the use of (9), proving

    h<=2D+(2C_inc/M_0)E_0.

This dependency order avoids circularly assuming a small hub set or small rectangle error to prove the same condition.

## 6. Absorption and constants

Substitution into the hub part of the same slack upper bound gives

    3F^(2/3)delta=3h/M_0
       <=6D/M_0+(6C_inc/M_0^2)E_0.

The multiplier of `E_0` is below one-half, so moving it to the left and doubling the remaining terms gives precisely

    E_0<=6ell F^(-1/3)+6F^(2/3)eta+4L_0+12D/M_0.

Here `F^(2/3)eta=F^(1/2)sqrt(s/M_0)`, `L_0=sqrt(M_0)F^(1/2)sqrt(s)`, and `D/M_0<=F^(1/2)sqrt(s)/M_0` over the stated range. The sum of their coefficients is `6/sqrt(M_0)+4sqrt(M_0)+12/M_0<=10sqrt(M_0)`, proving (13). All threshold, support and positivity conditions are still explicit hypotheses or have now been verified.

The actual removed mass `ell=F-f` was retained throughout. This lemma does not manufacture a matching meeting `ell<=F/M_0^2`, and the stated range of `s` cannot silently be extended in a later iteration. Any universal continuation must initialize and propagate those conditions and pay cumulative original loss, rather than import a previous weaker loss estimate under a new name.

## Disposition

PASS at the recorded source hash. The finite joint estimate uses information omitted by the separate scalar barrier: unloaded cross incidences, finite matrix error and the low-degree cap on loaded columns. It therefore does not contradict that limited barrier. No universal improved exponent follows from this audit alone. A complete new cutoff recurrence, all-prefix matching-loss control, source integration, independent further review and literature assessment remain separate tasks. Source rehash and whitespace validation accompany handoff.
