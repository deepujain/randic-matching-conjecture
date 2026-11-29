# Post-edit quantitative review

Compared the actual in-place `manuscript.tex` against the frozen `baseline manuscript` using the complete unified diff. Reviewed current edited source around the threshold recursion and table. Edited-source SHA256 at inspection: `36f9e4f30d875ebb65f0c71cbef67e26b3c13c84e89e226c9832aacf78097d51`. This report is tied to that snapshot.

## Verdict

No unintended mathematical change or proof defect identified. The actual threshold recursion implements the earlier quantifier clarification correctly. The indexed multiplier dictionary is accurate. Inserted harmonic equations are valid. One optional wording precision is identified below; it does not require a theorem or calculation change.

## Threshold recursion: circularity challenge and resolution

The actual revision fixes S_0 to validate the initial interface and core bound before choosing Q. It then defines

`S_(j+1)=max{1,S_j,max_(g in G_j) K_g^(1/a_g)}`,

where each gate is `F^(a_g)>=K_g`, `a_g>0`.

The gates are the table's **finite requirement column**, not its Q-dependent normalized-bound column. None of those finite requirements depends on Q. Their constants depend on explicit earlier interface coefficients or the current explicit formulas for A_1, L_fin, N and c'. In particular, `N=ceil(2/(3d)-6)` is determined by d, not the unknown mass threshold. The inherited gate `F>=S_j` merely repeats the separately included S_j and causes no circularity. Q is then selected as an envelope for already-defined initial data and explicit successor formulas.

The maximum identity makes the later induction legitimate: taking `d log` of the chosen successor threshold takes a maximum of the displayed normalized gate costs. The initial S_0 can depend on the finite earlier four-ninths construction, and Q may depend on S_0; the reverse dependence is absent. Thus the final k(F) remains a licensed finite choice, without uncontrolled implicit constants.

Optional additional sentence, if desired but unnecessary: “Here G_j consists of the finite requirements in the first column; these requirements are defined independently of Q.”

## Appendix A roadmap and dictionary

The dependency map accurately describes the proof: sharp paid comparison, surplus and moment tail, four-ninths witness plus all-hub count, fixed-exponent interface improvement, then uniform-round bounds. It does not replace any dependency by an assumption or suggest that an old surplus is credited again.

The dictionary explicitly limits the one-original-optimum invariant to each restriction schedule. That is compatible with the later fresh optimum at an outer step and the use of the old witness only to constrain graph parameters. Original degrees remain fixed even as the threshold partition changes.

The new indexed notation is accurate:

- d_j is the old support multiplier, with `D_(o,j)=d_j F^(1/3)`.
- t_j is the hub cutoff multiplier, `B_(o,j)=t_j F^(1/3+2delta_j)`.
- k_j, z_j, h_j multiply the unloaded-volume, surplus and hub-count bounds from the interface.
- delta_j and `d=delta_(j+1)` are exponents; neither is the degree multiplier d_j.

This agrees with the gates `F^(2d)>=2d_j` and `F^(2d/3)>=64/t_j`. No change in exponent indexing occurred.

## Inserted harmonic equations

The inserted neighbor-degree sum `sum_(N(u) cap Y) d_v <= b(d_u-p_u)+2m <= b d_u+2m` is valid. Cross expansion then gives exactly the inserted endpoint charge

`sum_u [2-2p_u/d_u-2b/d_u-4m/d_u^2]`.

Adding actual internal-X contributions once produces the original K_0 kernel, as stated. No factor-of-two or double-counting error was introduced.

All three inserted tangent bounds have the correct direction for b>=35. They give the existing endpoint numerator `196b^2-6409b-15552` when combined with the A bound; the narrow b=35 margin is preserved.

The inserted derivative equations are exact:

`Q_a=P/(b+1-a+E/P)^2-4b/L-4m/L^2-2m/(LP)`

and, at a=0,

`Q_E=-1/(b+1+E/P)^2+1/(b^2-5b)-b/P^2`.

The revision explicitly minimizes a at fixed actual E before decreasing E, preserving the validated path. The sign-sensitive final denominator replacement is unchanged from the frozen source and remains correctly restricted to the branch with positive excess numerator.

### Optional P3 wording precision

Immediately after the displayed Q_a formula, “Its reciprocal denominator is positive and at most (143/105)b” can be read as referring to the squared denominator in that displayed derivative. The intended bounded quantity is the unsquared expression. For exactness, replace that phrase with:

> The quantity $b+1-a+E/P$ is positive and at most $(143/105)b$.

The following inequality for the positive derivative term is already correct; this is only referent clarity. It has been reported promptly to the integrator.

## Other diff changes and limits

The changed sharpness cross-reference from the earlier asymptotic theorem to the stronger polylogarithmic theorem is valid. The tail-supremum statements are equivalent to the claimed uniform asymptotic constants when combined with the eventual bound and the same full-rank witness sequence. No constants, exponents, hypotheses or final scalar comparisons were inadvertently strengthened by the reviewed diff. Original core proof formulas remain intact apart from the explicitly checked explanatory insertions.

This was a bounded diff and inserted-equation review, not a fresh complete audit of the entire revised manuscript. No source or repository files were changed, no new enumeration was run, and no new delegates or external actions were used. Only this report was written.
