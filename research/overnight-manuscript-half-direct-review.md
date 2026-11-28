# Independent manuscript audit of the direct one-half remainder proof

Written 2026-11-28. **Verdict: PASS at the exact manuscript hash below.** The changed subsection integrates the direct loaded-row finite lemma and the controlled finite schedule correctly, establishing the absolute `O(F^(1/2))` theorem stated in the abstract and `quantR`. No mathematical correction is requested.

This is an independent symbolic integration audit, not formal verification, external human peer review, PDF layout certification or literature-priority assessment. The harmonic proof and other unchanged manuscript results are outside this assignment. Compilation success was reported by the integrator and was not rerun or certified here.

## Exact artifacts and boundaries

Audited `manuscript.tex`, SHA-256:

`565b63814b2c56cf634ab50f41a9dca8b5c3773b4de1595a508a162d5059b371`.

Read the full subsection **Loaded-row payment and the square-root remainder**, the abstract assertion, the preceding paid-comparison definitions, and the ensuing known-family remainder statement. Compared the integration with the independently audited sources:

- Direct finite input `overnight-randic-direct-loaded-rows.md`, SHA-256 `9c459555ea3b28c82031cf80913cb55662fb0b68f15f79b3e4a0456b6eb12caf`.
- Controlled schedule `overnight-randic-half-remainder.md`, SHA-256 `17b1e74921b03af533c28e27f47737f2e20ab3d198b2911326a63f64ef32132f`.

Both input hashes were rechecked unchanged. The proof appropriately replaces the schedule source's stronger preliminary mass hypothesis with the weaker directly proved row input; this audit checks that replacement rather than assuming it is cosmetic.

Only this review was written. Numerical/search diagnostic usage **0 seconds**, literature queries **0**, seed none. No numerical process, manuscript or other core/source edit, compilation, publication, commit, contact or delegation was performed.

## 1. Original unused payment and compatible finite debts

The original-degree definitions are consistent with the preceding proof. The endpoint exception equals the displayed weighted matching sum and is at most `eta U`. Subtracting the finer cross-inflation factor from the unused endpoint baseline leaves exactly the stated nonnegative Z, less that exception. Its `c_v=0` and omitted-isolate cases are retained. Thus `R>=A_0U+kappa R_B+Z` preserves the used weights and the full auxiliary cross index without transferring matching mass.

The loaded-volume estimates and finite Cauchy inequality still give `S_0^2<=8L_0ZY`. Square completion yields the original surplus certificate even when c is zero. Positive f implies positive T and Y, so its denominators and scalar minimum are legitimate.

The new notation Q_0 is exactly the earlier unloaded cross-volume defect K. Matching loads in `[0,1]` imply `Q_0>=0`; the identity `2T=Y-(J+Q_0)>0` is exact. Retaining both debts in the reciprocal expansion gives the manuscript's bound on E_0. The weighted moment identities and the original threshold split are unchanged, and they give the correct coefficient twelve in `tailR`. The extra Q_0 debt does not impair the J and g bounds used by that tail estimate.

## 2. Direct all-hub count

Under the stated finite specialization and `f>=F/2`, original degree counting gives `delta<=36/M_0^2<1/2` before the new hub count is used. The s-range gives `D<B` and `eta<1/2`. These facts establish all paid-ledger positivity independently.

The partial row incidences satisfy `sum k_u=Q_0` exactly. On a positive-load cross edge, the original nonhub degree is at most D, so the auxiliary degree c_v is also at most D. Multiplying its contribution by a load at most one and summing proves the row inequality. Each threshold hub has `a_u>B-h+1>=B/2`; hence expanding `C_u=a_u-k_u` and using the lower a_u bound yields precisely `h<=R_Bsqrt(2D/B)+2Q_0/B`.

Rows with no positive loads have all their cross incidences charged to Q_0. The h=0 case is immediate. No rectangle, positive cross-count hypothesis, lower bound on individual loads, or omitted outside row is required. All denominators in a nonempty row are positive.

With `Y<=54F^(4/3)`, `A_0>=1/2` and `f>=F/2`, the debt gives `Q_0<=11664F^(2/3)E_0`. Together with `R_B<=R/kappa<=3sqrt(2)F^(2/3)`, this proves the stated hub bound with coefficients six and 23328. The feedback coefficient is therefore 69984, as displayed.

## 3. Slack absorption and actual deficit

The positive-factor product estimate correctly retains all original loss `ell=F-f`. Substitution of the hub bound yields feedback coefficient `69984/M_0^2<1/2` and forcing coefficient `3/sqrt(M_0)+2sqrt(M_0)+18/M_0^(3/2)<=5sqrt(M_0)`. Moving feedback to the left proves `halfslack` under only the stated finite hypotheses.

The manuscript separately rearranges the exact slack definition for the actual deficit and retains `-E_0`. The same hub substitution makes its net coefficient `-(1-69984/M_0^2)<0`, so it can be dropped because E_0 is nonnegative. This proves `halfdeficit`; it is not an invalid inference that the slack upper bound alone controls the deficit.

## 4. Finite schedule, every original loss and weaker bootstrap

The chosen constants `G_0=10^12`, `A=G_0^4` and `F_0=A^12` match the accepted schedule. The finite tail coefficient is 279936, and the additional-mass coefficients are exactly 1679616 and `2799360sqrt(M_0)`, both below G_0. Adding all previous loss before normalizing by `F^(5/6)` gives the stated recurrence.

Initialization loses at most `36F^(5/6)` by original-degree vertex counting. Its normalized cutoff `s_0>=A^2` exceeds the stopping threshold `A^(3/2)`, so intermediate steps occur and the last intermediate cutoff indeed lies in `(A,A^(3/2)]`. The appended A cutoff decreases again, remains in range, and exceeds 288.

For intermediate steps, `sqrt(s)/s_next=s_next^(-1/4)` exactly. Reverse endpoints have powers `(3/2)^r`, and Bernoulli's inequality gives the displayed bounds `1/(A-sqrt(A))` and `1/(G_0-sqrt(G_0))`. With the appended step, every finite prefix has reciprocal sum below `3/A` and total normalized forcing below three. Amplification is below `exp(3/G_0^3)<3`, giving total normalized loss below 117 at every valid prefix.

The direct finite input requires only `f>=F/2`, rather than the stronger preliminary loss condition of the earlier rectangle specialization. This is exactly what the manuscript bootstraps: initialization satisfies it, and a valid next prefix has `ell_next<117F^(5/6)<F/2` since `F^(1/6)>=A^2>234`. Thus every invocation is justified before use. There is no circular appeal to final mass, reset of prior losses or hidden leftover requirement `ell<=F/M_0^2`.

## 5. Final theorem, all-F coefficient and statement strength

At final s=A, total lost mass contributes at most `351F^(1/2)` to `halfdeficit`; its other term contributes `5sqrt(M_0A)F^(1/2)`. This proves the displayed large-F bound. For `0<F<A^12`, the leading term divided by `F^(1/2)` is below `3A^2`, so adding that amount to the coefficient covers the bounded interval using `R>=0`. The above-leading class and `F=0` are also covered. All constants are absolute and independent of graph order, the original optimum and finite stage count.

The abstract and `quantR` state exactly this one-half remainder. The subsequent known family still shows that an `o(F^(1/3))` error is impossible and explicitly leaves sufficiency at one-third open. No obsolete endpoint or epsilon quantifier remains in this changed section. The earlier weaker sharp-coefficient theorem remains a valid preceding step. Novelty, harmonic results, PDF layout and publication are separate from this acceptance.

## Disposition

PASS at the recorded manuscript hash. The direct loaded-row simplification is integrated faithfully and supports the weaker bootstrap used by the completed finite schedule. All original payment, matching-loss, positivity, range and actual-deficit conditions remain justified. No mathematical repair is requested. Source rehash and whitespace validation accompany handoff.
