# Independent audit of direct loaded-row payment

Written 2026-11-28. **Verdict: PASS at the exact artifact below.** The every-row inequality with actual partial loads, all-hub count, finite absorption under the weaker hypotheses and actual-deficit estimate reconstruct correctly. No mathematical correction is requested.

This is a symbolic audit, not formal verification, external human peer review or literature-priority assessment. It accepts conditional finite lemmas. It does not itself establish a new matching-restriction schedule, universal exponent, or novelty of the simplification.

## Exact source and scope

Audited `overnight-randic-direct-loaded-rows.md`, SHA-256:

`9c459555ea3b28c82031cf80913cb55662fb0b68f15f79b3e4a0456b6eb12caf`.

The complete source was read. The paid positive-surplus ledger and cross-load debt are the previously read and audited sources `e52b5919343125a9bc3cd74faa9eaf5d2d045c073444db3f2d39bd8d94fc550f` and `65234899e5ccf43148295c26ec016e4a673df455c075df0a36545db7fe1dbe17`. This audit reconstructs the direct row argument and its weaker finite specialization; no spectral rounding result is needed.

Only this review was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, source/core edit, compilation, publication, commit, contact or delegation was performed.

## 1. Paid debt input

The exact identity `Y-(J+K)=2T>0` follows from `W=C_load+S`, and matching feasibility gives `K>=0`. Retaining `J+K` in the reciprocal denominator, then applying the finite scalar minimum and surplus square completion, gives `E_0>=2A_0f^2K/Y^2` as stated. This is compatible with the simultaneous matching debts; no original matching mass is transferred to the cross graph.

The original paid inequality also gives `R_B<=R/kappa`, because the used and surplus terms are nonnegative. The edge-free cross case is permitted; positive f still ensures the loaded internal quantities have positive denominators.

## 2. Every row, including rows with no positive loads

Each actual cross edge contributes at least its own load-weighted contribution to `R_B`, since its nonhub load lies in `[0,1]`. On an edge with positive load, the original nonhub degree is at most D and its bipartite cross degree is no larger. Hence

    R_B>=sum_(u in H) C_u/sqrt(a_uD).

The row loads and defects satisfy `C_u=a_u-k_u`, `k_u>=0`, and `sum k_u=K` exactly. If every `a_u>=a>0`, then

    sum_u C_u/sqrt(a_u)
       =sum_u[sqrt(a_u)-k_u/sqrt(a_u)]
       >=h sqrt(a)-K/sqrt(a).

The sign of the second term is handled correctly: increasing its denominator makes the negative term less negative. Rearrangement proves `h<=R_Bsqrt(D/a)+K/a`.

For a row with no loaded neighbors, `C_u=0` and `k_u=a_u`; its contribution has not disappeared, but is paid by the K term. Actual partial loads, including arbitrarily small ones, are fully represented. No lower load cutoff, row regularity, rectangle or unweighted support assumption is introduced.

Every threshold hub has original cross degree `a_u>B-h+1`. Thus `h<=B/2` permits `a=B/2`, proving equation (4). If `h=0`, both `R_B` and K are zero and the inequality is trivial. Actual edge denominators in the weighted sum are positive; zero-load terms do not introduce a reciprocal at an absent edge. The optional unweighted proposal has the stated weaker direction, since `r_u>=C_u` and therefore `sum(a_u-r_u)<=K`.

## 3. Weaker finite hypotheses and coefficients

From `F>=1`, the stipulated s-range and `M>=400`, the source has `D<=F^(1/2)<MF^(2/3)=B`. The degree bound `m<=18F^(4/3)` gives `delta<=36/M^2<1/2` before invoking the direct count. Also `eta<=M^(-1/2)F^(-1/12)<=M^(-1/2)<1/2`. Thus all finite paid-input factors are positive with `A_0>=1/2` and `kappa>=1/sqrt(2)`.

With `Y<=54F^(4/3)` and `f>=F/2`,

    K<=E_0Y^2/(2A_0f^2)<=11664F^(2/3)E_0.

The coefficient is `54^2*4`. Substitution into the direct count, using `R_B<=3sqrt(2)F^(2/3)`, gives exactly

    h<=6F^(1/2)sqrt(s/M)+(23328/M)E_0.

The first term multiplies `3sqrt(2)` by `sqrt(2/M)` and the appropriate degree powers; the second doubles 11664 and divides by M. Coarse positivity was established independently, so this count is not circular. If `c=0`, a nonempty threshold hub set with `h<=B/2` is impossible because its vertices would have degree at most `h-1<B`; the stated `h=0` convention is consistent.

## 4. Finite absorption without preliminary rectangle smallness

The exact slack definition and positive-factor inequality give the usual coarse upper bound. Replacing its hub term by the direct estimate yields feedback coefficient `69984/M^2` and forcing coefficient

    3/sqrt(M)+2sqrt(M)+18/M^(3/2).

For `M>=400`, `69984/M^2<=69984/160000<1/2`. Dividing the forcing coefficient by `sqrt(M)` gives `2+3/M+18/M^2<=5`, so moving the feedback to the left proves

    E_0<=6ell F^(-1/3)+10sqrt(M)F^(1/2)sqrt(s).

This reasoning only assumes the actual retained matching has `f>=F/2`. It requires neither a c lower bound nor a preliminary `ell<=F/M^2` condition. The older stronger conditions were used to obtain a rectangle error small relative to c; none is smuggled into this direct proof.

## 5. Actual deficit and interpretation

Rearranging the exact slack definition gives the displayed deficit upper bound with `-E_0` retained. Substituting the same direct hub estimate makes its net slack coefficient `-(1-69984/M^2)`, which is nonpositive. Discarding that term and applying the forcing coefficient bound proves

    Def<=3ell F^(-1/3)+5sqrt(M)F^(1/2)sqrt(s).

This is an estimate for the actual deficit, rather than an inference from the slack upper bound alone. All old matching losses remain in ell; no new restriction schedule or small cumulative-loss conclusion is implicit.

The comparison with the earlier rectangle input is accurate: its count coefficient `2C_inc=23424` produces feedback 70272, while the direct coefficient is 23328 with feedback 69984. The direct first term need not pointwise improve `2D`, so the source correctly preserves the separate structural role of the rectangle conclusions. Historical novelty and the universal continuation remain separate questions.

## Disposition

PASS at the recorded hash. The source proves the stated finite direct all-row payment and conditional absorption with no missing original-degree assumption, unloaded-row omission or circular smallness step. A later universal theorem must separately initialize and propagate its matching-loss and cutoff hypotheses. Source rehash and whitespace validation accompany handoff.
