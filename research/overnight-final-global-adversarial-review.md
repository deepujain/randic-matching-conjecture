# Bounded global adversarial review of the Randić proof chain

Reviewed source: `manuscript.tex`.

SHA-256: `0ed1452320362532f6e950cd6539b0c61432438acecfdd1f66292959513c5c96`.

Review date: 28 November 2026 (UTC). The assignment was an independent, bounded adversarial reading of the current manuscript, with particular attention to original edge weights, spectral assumptions, the half-power and four-ninths witnesses, and the full polylogarithmic remainder. Earlier review verdicts were not used as correctness premises. No manuscript changes, external source queries, numerical experiments, or experiment processes were performed.

## Verdict and limits

**No concrete mathematical defect or counterargument was found in the audited Randić proof chain.** In particular, I did not find an unlicensed strengthening of the old witness, a reuse of spent edge weight as fresh credit, a circular retained-mass assumption, or an uncontrolled dependence on the number of outer rounds in the polylogarithmic theorem.

This conclusion concerns the definitions and Randić argument through the end of the polylogarithmic theorem, approximately source lines 1–1359 at the hash above, together with the Randić sharpness constructions. It is a bounded mathematical review, not a formal verification, a referee certification, or a certification of novelty. The later harmonic arguments, especially the eventual finite additive endpoint theorem, did not receive a comparably detailed audit in this pass and are outside this verdict.

The connected-graph order inequality `R >= sqrt(n-1)` is treated as an explicit classical input. Its disconnected extension was checked directly. The cited source, theorem numbering, attribution, and historical-priority assertions were not authenticated externally. The spectral estimates needed for the subsequent Randić analysis were derived directly rather than accepted on citation authority.

## Checks made independently

### Definitions, classical input, and spectral reductions

The graph assumptions are finite, simple, undirected, with original degrees retained after matching restriction. Removing isolates preserves every quantity used. A nonempty graph has `F >= 1`; each fractional matching edge weight is at most one.

For `S = sum_edges sqrt(d_u d_v)`, the degree-vector Rayleigh calculation gives `S <= m rho`; reciprocal Cauchy gives `m^2 <= R S`; and the adjacency Frobenius bound gives `rho^2 <= 2m`. Thus `m <= 2R^2` is available without a connectedness assumption. Applying the same argument to the auxiliary bipartite cross graph gives its index at least `sqrt(c)`, with the empty-cross case handled separately when appropriate.

The complementary-weight inequality has positive denominators when `m > F`. Its constrained minimization at `T = m` is used only in the regime `m <= 2F^2`, where the unconstrained minimizer is at least `m`. The displayed polynomial decomposition for the remaining large-`F` case expands correctly. The small-`F` case uses the stated classical order input; the concavity and endpoint comparison are valid. The disconnected extension follows from summing the component inequalities and using each nontrivial component's order at least two.

The rank bridge is also valid: a symmetric rank-`r` matrix has a nonsingular principal minor of order `r`, and a nonzero permutation term in this zero-diagonal minor supplies disjoint cycles. Weight one on two-cycles and one-half on longer cycles gives a feasible fractional matching of mass `r/2`. Odd cycles must remain fractional, as the manuscript does.

### Original edge-weight accounting

I expanded the refined identity in the four-ninths proof directly. With the manuscript's `alpha_v`, `lambda_v`, and `chi_v`, the terms `Z - epsilon + G` at a nonhub reduce to

`[(q_v - ell_v)/sqrt(B) - q_v alpha_v lambda_v] / (2 sqrt(d_v))`.

The first part is the unused internal endpoint baseline; the second is exactly the inflation caused by replacing the nonhub's original degree by its cross degree. The ordered endpoint sum in `Xi`, including its factor one-half, restores the difference between that baseline and the original unused edge weights. Thus

`R = U + modified_X + R_HH + Z - epsilon + G + Xi`

accounts for the original index exactly. Both remainders are nonnegative under the stated degree threshold. At zero cross degree, the defined zero values of `alpha_v` and `lambda_v` make the identity consistent. A positive-load vertex has an internal matching neighbor, so the subsequent uses of its internal degree do not introduce a division by zero.

The additive exception estimate follows from the exact reciprocal-variance identity for `g`. Edges touching the low-degree set have degree-product square root at most `tau/2`, which pays their entire exception using at most `4 eta g`. The high-degree, small-cross-degree vertices are paid by the stated fraction of `Z`. The remaining vertices split into the actual-cross contribution and the small/large internal-degree cases. Overlap in these upper estimates only weakens the resulting bound; it does not create extra credit.

### Debts, tails, and scalar completion

The exact relation `2T = Y - (J + Q_0)` retains both degree imbalance and unloaded cross volume. The estimate `S_0^2 <= 8 sqrt(DB) Z Y` uses original degrees and valid load bounds. The square completions yield the displayed scalar coefficient `K_* = 3/2^(1/3)`.

The moment tail has the stated alternative: an edge with an endpoint degree greater than `M >= 8 tau` either has large degree-product square root, paying through the reciprocal variance, or has a large square-root degree imbalance, paying through `J`. It bounds removed matching mass, not an edge count. Because the cutoffs always refer to original degrees, the same tail argument remains valid when the current hub partition changes.

The deficit bounds are obtained by rearranging the exact slack definition while retaining its negative slack term. They do not follow merely from an upper bound on nonnegative slack, and the manuscript does not make that invalid substitution.

### Half-power witness and four-ninths restart

The half-power loaded-row argument counts hubs with no loaded neighbor through `Q_0`. The finite two-thirds-power cutoff schedule bounds both accumulated forcing and amplification uniformly over its length. Its initialization and every-prefix loss estimate license `f >= F/2` inductively, before the next use of the certificate.

The resulting old witness has actual cross volume of order `F^(4/3)`, unloaded debt of order `F^(7/6)`, and actual surplus and hub count of order `F^(1/2)`. The surplus bound follows by retaining half the old surplus during completion. Combining it with the bound on `S_0` gives the claimed positive cross volume eventually, with fixed constants and thresholds.

When the threshold is lowered for the four-ninths proof, each new hub contributes a distinct old surplus summand. This bounds all new hubs, including unloaded ones. Old loaded vertices remain nonhubs, so their old loaded cross incidences remain available to prove positive new cross volume. These are restrictions on the original graph. Neither old matching mass nor old surplus is inserted into the fresh matching ledger.

The fresh optimum, initial loss, exception estimates, and finite cutoff recurrence have the stated four-ninths exponents. All sufficiently-large-mass requirements at this seed stage are finite and fixed before starting its schedule. The bounded remaining range can be covered by an enlarged absolute constant.

### Reserved cross index and all-hub lemma

The weighted top-row argument correctly bounds the squared norm of the load-weighted cross matrix using the largest loaded row sums. Its difference from the full cross Gram matrix is positive semidefinite with trace `Q_0`. Consequently loaded incidence outside the selected rows is bounded by the spectral gap.

The reciprocal-Cauchy lower bound on the selected loaded rows leaves an actual nonnegative remainder containing every complete cross row outside that selection. In deriving its upper bound, the manuscript substitutes separately valid upper bounds on debts of the same slack; it does not spend those debts a second time as positive terms. Original hub-internal weight is used once through the paired allowance, and surplus is used with its reduced coefficient.

The all-hub count uses simplicity and `h <= B/2` to lower-bound each full remaining row. Before this lemma improves the seed hub exponent, the preexisting weaker count and positive cross volume already imply the required lower bound on the cross factor. This avoids circular use of the improved hub count.

### Outer interfaces and the full polylogarithmic theorem

I checked both the fixed-exponent interface and the modified uniform iteration. The latter uses positive exponent gaps to absorb old upper coefficients into explicit threshold requirements. Old support remains below the new lowest threshold. For every adaptive `B(D)`, any lost old loaded incidence is paid by an old hub row of original degree at most `B_max`. The new cross coefficient is halved and carried forward; it is not reset to its seed value.

The preliminary half-sized exponent drops give a normalized recurrence with multiplicative increment of order `F^(-2d)` and forcing of order `F^(-d/2)`. The displayed two gates control their accumulated effects over the entire preliminary count. In particular, an exponential-in-step-count bound is not silently retained here. The late schedule then has the already verified geometric bounds.

The mass gate licenses initialization and every prefix chronologically. The other gates uniformly license positive cross volume, current support, the exception split, tail cutoffs, late initialization, and the final lower bound on the cross factor. I did not find a missing assumption introduced by changing the partition or restarting with a fresh optimum.

The regenerated coefficients depend polynomially on the reciprocal new cross coefficient; inherited upper coefficients enter the explicit gates instead. I checked the normalized threshold table, including the four exponent ratios and the preliminary step count. Taking a maximum of threshold requirements, with the inherited normalized threshold contracted by three-quarters, gives the stated uniform bound on `delta_j log(S_j)`.

Only after these uniform coefficient and threshold estimates does the proof choose the finite stage `k(F)`. The maximality comparison gives the stated logarithmic multiplier, and the selected stage meets its actual inherited threshold. This is a valid use of finitely many proved stages for each graph; it is not a limit of uncontrolled stage-dependent constants. Nonnegativity of `R` covers the bounded remaining mass range with the displayed absolute coefficient.

## Additional adversarial edge cases and sharpness

I specifically checked disconnected graphs, zero-load rows and columns, zero cross degree at a nonhub, a potentially empty hub set before cross positivity is proved, partial fractional loads, nonintegral degree thresholds, and the possibility that changing a threshold would reclassify a loaded old vertex. The hypotheses and conventions used in the audited proof handle these cases. Once a later argument divides by cross volume or hub count, its preceding estimates have already made those quantities positive.

For the one-matched `K_(t^3,t)` family with even `t`, the described matching covers all vertices, and the original-degree formula for `R` is correct. Direct expansion gives `K_* F^(2/3) - R = t + 1/8 + O(1/t)`. This excludes a universal `o(F^(1/3))` error. It does not establish necessity of a logarithmic factor, and the manuscript does not claim that implication. The matrix identity for the two-matched bipartite family also verifies its full adjacency rank and the stated power obstruction.

## Delivery boundary

The only file written by this review is this report. The reviewed manuscript was rehashed at handback; the result is recorded with the handoff. The conclusion should be carried forward as “no concrete defect found in this bounded audit of the Randić chain,” with the classical-input and harmonic-scope limits above preserved.
