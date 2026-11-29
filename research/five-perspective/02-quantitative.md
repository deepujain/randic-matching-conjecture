# Reviewer 2: quantitative extremal combinatorics and asymptotic proofs

## Scope and conclusion

Reviewed frozen `baseline.tex`, SHA256 `d66c92f6cec926c8e2506db6a557840f34d52b0c8320bc6ea8dfc4a77febd1d7`, supplied baseline revision `d09b89a5c8261e64b084eaddbf2788286efeb07f`. Read the full manuscript; concentrated reconstruction on Appendix A, its paid ledger, all-hub lemma, nested finite schedules, coefficient propagation, and graph-dependent final round. No prior PASS reports were used. This is an separate symbolic model audit, not formal verification or a historical novelty review.

**No fatal proof gap or numerical contradiction identified in the assigned quantitative argument.** The polylogarithmic correction has a valid finite-round justification on this reconstruction. The all-hub lemma does count unloaded rows and keeps partial matching loads. One low-priority exposition improvement is recommended below. This conclusion does not independently certify every harmonic estimate to the depth of Appendix A.

## Coverage checklist

- Main theorem, scalar constrained minimization, rank bridge, both sharpness constructions: read and checked for compatibility with quantitative statements.
- Appendix A.1 paid cross comparison and 3/5 exponent: reconstructed payment and exponents.
- Loaded-row square-root estimate: reconstructed surplus square, debt bounds, moment tail, original-loss recurrence, and every-prefix bootstrap.
- Four-ninths step: checked old surplus as structural evidence, independent fresh optimum, fixed new partition, and allowance exponent.
- Lemma `allhubR`: independently reconstructed all three components (spectral debt, reserved cross remainder, actual surplus bound).
- Fixed epsilon iteration: checked interface exponents, threshold positivity, and carrying rather than resetting the cross coefficient.
- Polylog iteration: checked halved preliminary drops, constant propagation, normalized threshold table, and final finite choice of k(F).
- Appendix B and verification appendix: full reading; not a separate deep certification of their individual rational constants.

## Adversarial objections and resolutions

### 1. Does the all-hub spectral argument quietly discard rows with zero or partial load?

Potential severity: P1 / fatal if true. Location: Lemma `allhubR`, weighted top-row assertion and reserved remainder.

Objection: A spectral concentration argument based on loaded columns need not control many extra hubs with no loaded incidences. In particular, a rectangular heuristic would be insufficient, and replacing fractional loads by column counts would fail.

Counterargument and reconstruction: With V = M diag(sqrt(ell)), the nonzero column vector t_v = sqrt(ell_v) gives

`[(V^T V)t]_v/t_v = sum_{u adjacent v} C_u <= sum_{u in I} C_u`.

Here each positive-load column has at most k neighbors, and I contains the k largest weighted row sums C_u. Thus `||V||^2 <= sum_I C_u`. The PSD remainder `MM^T - VV^T` has trace exactly Q0, hence

`sigma^2 <= sum_I C_u + Q0`, while `c = sum_all C_u + Q0`.

It follows that `sum_outside_I C_u <= c-sigma^2 = g_sp`. This statement is genuinely weighted. The subsequent remainder X_rest includes full modified rows outside I, even when C_u=0. Every such row is at least `(1/2)sqrt(B/h)` when h<=B/2. Therefore `h-k <= 2sqrt(h/B) X_rest <= sqrt(2) C_rest E`.

Resolution: **Dismissed with derivation.** Zero and partial loads are retained in Q0 and X_rest. No rectangle hypothesis is used. The degree bound `k<=floor(D)-1` follows from a positive-load vertex having an internal matching neighbor, so `d_v>=c_v+1`.

### 2. Is the hub-internal allowance P or surplus Z spent twice?

Potential severity: P1 / fatal if true. Locations: `addslack`, `reservedpreledger`, `reservedcrossbound`, `actualsurplusupper`.

Objection: Deriving separate bounds for Q0, g_sp, X_rest and Z from the same slack might restore already spent index and invalidate the leading coefficient.

Counterargument and reconstruction: Starting from the one actual inequality

`R+epsilon_* >= f^2/T + (1-4eta)g + tildeX + R_HH + beta Z`,

the spectral estimate yields a simultaneous lower bound on E containing Q0 and g_sp. A separate use of the same original inequality bounds X_rest by `E+2(Q0+g_sp)/sqrt(c)`. Substitution then gives an upper bound, not an additional positive credit, on X_rest. In both uses the paired payment is `tildeX+R_HH >= sqrt(c)-P + ...`; R_HH is not added again.

For Z, the actual inequality is

`E >= beta Z + 2L0/beta - sqrt(8L0 Z) = (sqrt(beta Z)-sqrt(2L0/beta))^2`.

It yields `Z<=2E/beta+4L0/beta^2`. This bounds the original Z with its reduced beta; it does not restore the fraction consumed by the exception estimate.

Resolution: **Dismissed.** These are alternative consequences of the same actual slack, and the downstream argument uses them only as upper bounds on structural quantities or losses.

### 3. Does changing the partition invalidate old matching support or cross volume?

Potential severity: P1 / fatal if true. Locations: `outercross`, `slackcountgates`, `slackcrossgates`.

Objection: A high current cutoff B(D) can exceed the old hub cutoff and remove old cross rows; a lower cutoff can put old matching vertices into the hub set. Either would invalidate the inherited lower bound on c.

Counterargument and reconstruction: The support gate places all old loaded degrees strictly below B_low. Thus old loaded vertices stay nonhubs for every current B(D)>=B_low. Lowering the hub threshold preserves all old loaded incidences; raising it can remove only old hub rows, each of degree at most B_max. The retained loaded incidence count is therefore at least `c_o-Q0,o-h_o B_max`. Its two loss exponents are `1+delta` and `1+delta-d`, both below 4/3, and the displayed two cross gates pay their coefficients with one quarter of c_* each. The current cross coefficient is c'=c_*/2 and is propagated forward.

Resolution: **Dismissed.** The proof establishes positive current cross volume before invoking a current slack. The old witness is only a graph-structural witness; its lost matching mass is never substituted into the fresh optimum's ledger.

### 4. Is the finite restriction schedule circular in its assumption f>=F/2?

Potential severity: P1 / fatal if true. Locations: `tailR`, `halfrecurrence`, preliminary and late polylog schedules.

Objection: The next retained mass might already be too small when the tail estimate is applied, or losses from earlier restrictions might be forgotten.

Counterargument and recomputation: With `a=1-4eta>=1/2`, `Y<=54 F^(4/3)` and `f>=F/2`, the tail prefactor is at most

`12Y^2/(a f^2) <= 279936 F^(2/3)`.

Also `T/f<=36 F^(1/3)`, so the next cutoff multiplier 288 suffices. In the polylog preliminary ladder, the loss is the total original loss `L=ell/F^(2/3+d)`, not just incremental loss. Half-sized drops give forcing exponent at most `-d/2` after normalization. The gates `F^(d/2)>=N` and `F^(2d)>=839808N` bound forcing and amplification over every prefix by `L_pre=3(36+J_*)`. The late schedule bounds each prefix by `L_fin=3(L_pre+3)`. Finally `F^(1/3-d)>=2L_fin` validates the seed and each successor chronologically. The current mass, rather than a future mass, licenses each invocation.

Resolution: **Dismissed.** Every invocation has an earlier validated mass bound. The infinite-looking number of possible cutoff scales contributes bounded geometric sums over the actual finite schedule.

### 5. Does the graph-dependent k(F) illegally use constants that diverge with k?

Potential severity: P1 / fatal if true. Locations: source lines 1506-1625.

Objection: Fixed-epsilon estimates alone cannot justify replacing epsilon by a graph-dependent value. The previous fixed-exponent proof even has a 2^N coefficient, so a naive diagonal argument would fail.

Counterargument and recomputation: The polylog proof changes the preliminary drops and pays N through thresholds, eliminating 2^N from propagated coefficients. At a successor, all propagated coefficients are at most `M(c')^(-2)`. Since `c_j=c_0/2^j`, choosing Q as stated gives every round-j coefficient at most `Q^(j+1)`.

For thresholds the normalized inherited cost contracts by 3/4. The largest new table entry is at most `5(j+2)log Q`; the proposed envelope is `10(j+2)log Q`. Checked the four maximum exponent ratios: 3/8, 3/11, 1/3, and 1/4, attained or bounded at delta=1/9. Also `N=ceil(2/(3d)-6)<=8(4/3)^j<=Q^(j+1)`. In particular the two N gates cost at most `2(j+1)log Q` and `(j+2)log Q/2`, respectively. Taking a maximum of finitely many sufficient thresholds is correct; summing them would be unnecessary.

Thus `log S_j <=90(log Q)(j+1)(4/3)^j` and `C_j<=Q^(j+1)` hold uniformly before k is selected. Maximality of the licensed k gives

`delta_k log F < (4D_*/27)(k+2)`,

and hence `log C_k+delta_k log F <=15(log Q)(k+2)<=90(log Q)log log F`. The resulting fixed logarithmic power is valid. On the bounded interval `F<exp(D_*)`, the required factor is at most `K_* F^(1/3)<3Q^30`; the displayed C=3Q^30 2^P supplies it because log(2+F)>=log 2>=1/2.

Resolution: **Dismissed.** This is a controlled finite diagonal argument, not a limit in hidden constants. It supports a fixed polylogarithmic remainder and does not support bounded O(F^(1/3)).

## Actionable exposition improvement

### P3: explicitly define the threshold sequence by the gate maximum

Location: source lines 1540-1544 and 1588-1590.

Exact concern: The wording currently says to let S_j be “a sufficient threshold,” then proves an upper bound on S_j. An arbitrarily enlarged sufficient threshold need not satisfy that upper bound. The intended existential choice is clear from “Taking the maximum,” so this is not a fatal mathematical gap, but specifying the recursion removes an avoidable quantifier ambiguity at the decisive uniformity step.

Counterargument: In ordinary proof convention a sufficient threshold can be chosen as small as the construction requires, and the next paragraph indeed identifies the maximum of all gates. The proof already supplies everything needed.

Resolution: **Missing exposition only; optional repair before wider circulation.** Replace the introduction of S_j by concrete prose such as:

> Choose S_0 to validate the initial interface and core bound. Recursively, choose S_{j+1} as the maximum of S_j, 1, and the explicit lower bounds on F furnished by every gate in the following table. We now bound these chosen thresholds simultaneously with all propagated coefficients.

No theorem or constant changes are needed.

## Limits and disposition

No source edits, repository changes, new experiment pools, paid computation, or outside contacts were performed. No proof-assistant result or exhaustive graph computation is asserted. The qualitative dependencies and quantitative constants stated above were recomputed from the frozen manuscript.

Disposition: **Appendix A passes this bounded independent quantitative audit, with one optional P3 clarification and no identified fatal proof gap.** Await cross-examination before treating the combined review as closed.
