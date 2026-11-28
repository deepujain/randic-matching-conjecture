# Independent audit of the original top-hub paired payment

Written 2026-11-28. **Verdict: PASS at the exact artifact below, with the accepted weighted top-row input and the stated finite hypotheses.** The original spectral credit, clipped paired allowance, nonnegative new slack and simultaneous debts, quadratic estimate, branch restriction and separate-envelope barrier reconstruct correctly. No mathematical correction is requested.

This is a symbolic audit, not formal verification, external human peer review or literature-priority assessment. It accepts finite conditional statements and their limitations, not a new universal remainder exponent.

## Artifact and input boundary

Audited `overnight-randic-top-hub-payment.md`, SHA-256:

`6edc500d0c66d969cd213071c0a87b57c59f49e62186ded8e0295e6b4a2e39f8`.

Read the complete source and directly reread the weighted matrix argument in `overnight-randic-weighted-row-frontier.md`, source SHA-256 `f0c6a5fcd445ce2e5a35404754efbbd4eba8d1f11bdb0e01fa57fe7f81c4aadb`. The parent reports that dependency now has an exact-source PASS audit; the candidate source's provisional wording therefore does not change its logical dependency. The direct original hub calculation does not depend on that matrix result.

The paid and surplus ledgers `0a23d1b159654cff7c5aa9aae2ad7f0484860dd484925760d7f9e97c22e77e2a` and `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f` were directly read in preceding assigned audits. Only this review was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, source/core edit, compilation, publication, commit, contact or delegation was performed.

## 1. Original spectral credit and clipping

The degree vectors have exactly the stated squared norms `c+2e` and c. Their cross bilinear form is at most `sigma sqrt(c(c+2e))`. Reciprocal Cauchy therefore gives

    X_tilde>=c^2/[sigma sqrt(c(c+2e))]=lambda c/sigma.

The Frobenius bound gives `0<=g_sp<c` when c is positive. Applying `(1-t)^(-1/2)>=1+t/2` with `t=g_sp/c` supplies the retained gap term. The elementary inequality `1-(1+2e/c)^(-1/2)<=e/c` bounds the remaining loss. Adding the actual R_HH yields the untruncated paired allowance `e/sqrt(c)-R_HH`.

If that allowance is negative, the resulting positive extra credit can be dropped; if it is nonnegative, it is paid exactly as displayed. Thus clipping it to P is valid in both cases. Zero-cross rows have no denominator in an edge sum, while their internal degrees remain represented in `c+2e`. The section assumes `c>0` throughout, as required for lambda, sigma and reciprocal cross expressions.

## 2. New slack and single-use accounting

The original paid ledger before hub normalization is `R>=A_0U+X_tilde+R_HH+Z`. Inserting the paired bound spends R_HH once, within P. The nonhub surplus Z is then used for its original square completion, with coefficient one on `sqrt(c)` and consequently additive payment `2L_0`.

The exact identity `2T=Y-(J+K)>0` permits retaining both matching-volume debts in the reciprocal bound. Subtracting the scalar minimum of `2A_0f^2/Y+sqrt(Y)` gives exactly equation (2), including the nonnegative gap term `lambda g_sp/(2sqrt(c))`. The new E is nonnegative, and both its K and spectral-gap consequences follow. No kappa factor remains in the leading term, and no R_HH or Z credit has been retained for a second independent use.

The relative matching exception still has its original payment `sqrt(D/B)U`; its omission from the new hub-leading factor does not eliminate that separate cost.

## 3. Weighted top rows and finite quadratic constants

The weighted top-row lemma itself is a matrix statement about actual partial loads: it bounds outside row cross volume by `g_sp+K`. Its proof does not require the previous kappa-based slack. Substituting the new bounds on those two quantities is therefore legitimate. Positive retained columns have an internal matching neighbor, so their cross degree satisfies `k<=max(0,floor(D)-1)` as stated.

If all rows have degree at least a, dividing the outside volume by a counts all outside hubs. With the explicit `h<=B/2` hypothesis, original degree thresholds give `a_u>B-h+1>B/2`. This proves (4)-(5), using simplicity to bound `e<=h^2/2`. The source does not derive this positivity hypothesis from the quadratic estimate itself.

Under (6), `2sqrt(c)/lambda<=12F^(2/3)` and `Y^2/(2A_0f^2)<=11664F^(2/3)`, giving exactly `Q_E<=11676F^(2/3)`. In the square in (5), the outside-row coefficient becomes 23352. Using `(x+y)^2<=2x^2+2y^2` and `1/sqrt(c)<=sqrt(12)F^(-2/3)` yields the first coefficient below four and the quadratic coefficient below `4*(23352)^2<3*10^9`. Thus the stated C_quad is sufficient with the correct F and B powers.

The new E definition has no hub-relative leading loss. Its upper bound includes the retained matching-mass loss, the relative matching exception, `2sqrt(DB)` and the single P term. Combining with the quadratic P estimate and `k<=D` proves equation (8) with nonnegative A_base and b_quad.

## 4. Branch condition and remaining payment barrier

The added hypothesis `E<=1/(2b_quad)` gives `b_quad E^2<=E/2`, hence `E<=2A_base`. Without it, every `E>=1/b_quad` satisfies the quadratic inequality for nonnegative A_base. The source correctly declines to select the small branch automatically or claim that c positivity and `h<=B/2` have been proved at arbitrary lower thresholds.

The orientation exponent `5/6-3b/2` follows by multiplying `F^(2/3)/B^2` by a proposed scale `sqrt(DB)` at natural D. It is explicitly conditional scale arithmetic, not a manufactured slack bound.

The matching-exception and surplus envelopes have exact product `F^(2/3)D`; their maximum is at least `F^(1/3)sqrt(D)` for every positive B, including nonpower choices. At natural cutoff this has one-half power. Their equality occurs at `B=F^(2/3)`. This limits retaining those two bounds as independent payments and does not imply any graph realizes both costs or that the universal one-half exponent is optimal.

## 5. Sharp-family paired allowance

For the matched `K_(t^3,t)` core with clique hubs, the cross matrix is complete bipartite, so `g_sp=0`, and the original values of c, e and R_HH in the source are exact. Here `e/sqrt(c)=(t-1)/(2t)` and the displayed subtraction is positive for even `t>=2`, so its expression for P is exact and tends to one-half.

The previously reconstructed expansion `X_tilde=t^2-1/2+1/(2t)+O(t^(-2))`, together with `R_HH=O(1/t)`, gives `sqrt(c)-X_tilde-R_HH->1/2`. Thus the paired allowance is asymptotically exact on this family. Replacing the coefficient one on `e/sqrt(c)` by any fixed smaller coefficient would give limiting allowance less than one-half, with zero gap debt, and fails. This is a finite-payment-form obstruction rather than a lower bound on a universal remainder order.

## Disposition

PASS at the recorded hash with its exact accepted matrix dependency. All hypotheses, constants, single-use payments and branch limitations are maintained. No new exponent, universal small-branch selection, classification or historical novelty is certified. Source rehash and whitespace validation accompany handoff.
