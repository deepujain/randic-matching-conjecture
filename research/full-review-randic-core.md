# Full critical review: Randić core

Baseline commit: `b6f3e8fda0069f2159b952b09a56f2eae3918d17`.

Baseline manuscript SHA-256: `0ed1452320362532f6e950cd6539b0c61432438acecfdd1f66292959513c5c96`.

Assigned coverage: every paragraph, sentence, definition, and displayed argument in `manuscript.tex`, baseline lines 1–688. The numbered source was read in full for this review. Earlier review labels or conclusions were not used as premises. Only this report was written; no manuscript edits, numerical searches, delegates, or publication were undertaken.

## Result

I found no demonstrated false inequality or invalid theorem implication in the core Randić proofs through the four-ninths remainder. There are four localized comments below: one scope correction and three exposition/domain clarifications. None requires changing a proved constant or exponent. The coverage ledger records what was checked, including ranges without findings, rather than asserting blanket correctness.

The abstract's later polylogarithmic and harmonic claims were checked for consistency with their later theorem statements. Their complete proofs are assigned to the other mathematical reviewers and are not certified by this core review. The classical connected-order theorem and external attribution claims remain source-validation dependencies: I checked their stated mathematical use, not the original publications. The empty-graph and disconnected extensions and the spectral statements used here were checked directly.

## Comments for the lead's disposition

### RC-01 : P2, qualify the abstract's open-endpoint claim

- **Source:** lines 26–29, particularly line 27; compare lines 494–497.
- **Observation:** “The bounded-multiplier one-third endpoint remains open” can be read as a claim about the state of the literature. The actual proof establishes that this endpoint is not obtained here; line 497 already uses the narrower “remains open here,” and the manuscript separately says priority is unconfirmed.
- **Rationale:** A bounded internal proof review and an incomplete literature audit do not establish global open-problem status. The distinction matters in the abstract, where readers see the strongest summary first.
- **Proposed correction:** Replace the sentence with “A bound with error `O(F^{1/3})` is not established here.” This preserves the precise unresolved result of this manuscript without asserting a literature conclusion.
- **Validation:** Confirm the same distinction in the later endpoint discussion and public summary. No mathematical constants or proof changes are needed.

### RC-02 : P3, make the used/unused split and summation domain explicit once

- **Source:** lines 168–173; later bare vertex sums at 295–304, 323, 526, and 530.
- **Observation:** The proof introduces “loads” and “used and unused contributions” by name, while later exact accounting relies on their precise weighted definitions and on bare vertex sums being over nonisolated vertices of `N`.
- **Rationale:** The intended definitions are mathematically recoverable, but writing them once makes the original-degree ledger self-contained and prevents interpreting “used” as an unweighted support restriction. It also removes the need to infer the domain of `q_v`, `c_v`, `chi_v`, and `lambda_v` in later unqualified sums.
- **Proposed correction:** At the split, give `ell_v = sum_{e incident to v} z_e`, `U = sum_{uv in E(N)} z_{uv}/sqrt(d_u d_v)`, and `V_0 = sum_{uv in E(N)} (1-z_{uv})/sqrt(d_u d_v)`. State that zero weights are assigned to edges outside the retained matching and that unqualified vertex sums in this partition argument run over nonisolated `v in N`. Keep `sum_e` over original graph edges with these zero weights.
- **Validation:** Check the added convention against every vertex sum through line 688 and against the later all-hub lemma. The convention should preserve the existing quantities exactly.

### RC-03 : P3, restrict the exception quotient to positive-load vertices

- **Source:** lines 550–557, especially “At the remaining vertices” and `(ell_v/q_v) Z_v` at lines 553–555.
- **Observation:** The intended remaining set consists of positive-load vertices after the previous cases. Taken literally as all remaining vertices, it may include `ell_v = q_v = 0`, making the displayed quotient undefined even though both the exception and surplus summand are zero.
- **Rationale:** Positive load ensures an internal matching neighbor and hence `q_v >= 1`, which is precisely the missing explicit domain for this division. No additional assumption on the graph is needed.
- **Proposed correction:** Say “Vertices of zero load contribute no exception. At the remaining loaded vertices, where `c_v >= r_*`, ...”. The quotient is then well-defined. Alternatively define this term as zero when `q_v = 0`, but explicitly restricting to loaded vertices is cleaner.
- **Validation:** Retain `sum ell_v <= 2f` on each case and the global `sum ell_v = 2f` upper bound. The existing constants in `addex` remain valid.

### RC-04 : P3, specify the base in the reverse schedule estimate

- **Source:** lines 451–462.
- **Observation:** “In reverse order the intermediate endpoints have exponents `(3/2)^r`” leaves the base of those powers implicit. The last intermediate value generally exceeds `A` and is not equal to `A`.
- **Rationale:** The displayed geometric bounds are correct, but a precise indexing statement avoids suggesting that the endpoints are exactly `A^{(3/2)^r}`. This estimate is reused in the four-ninths and later iterations.
- **Proposed correction:** Let `j` be the number of intermediate steps and `s_*` the last intermediate value. Write: “In reverse order the intermediate endpoints are `s_*^{(3/2)^r}` for `r = 0, ..., j-1`, with `s_* > A`. Hence each is at least `A^{1+r/2}`.” Apply the same indexing to the one-quarter powers in the forcing sum.
- **Validation:** The geometric series remain `1/(A-sqrt(A))` and `1/(G_0-sqrt(G_0))`; the appended final cutoff remains a separate term. No recurrence changes are needed.

## Paragraph and display coverage ledger

Every nonblank source line in the assigned interval is included below. “No finding” means no specific defect was established in the described check, not formal certification. Blank lines and structural commands are included in the adjoining ranges.

| Baseline lines | Material checked and result |
| --- | --- |
| 1–14 | Preamble, theorem environments, title, date, and abstract opening. No source-level issue found; rendered layout is the lead's separate check. |
| 15–21 | Constant-one theorem, matching and rank consequences, single-edge sharpness, power obstruction, and explicit finite refinement agree with their proof statements. The later sharpness construction supplies the announced power obstruction. No finding. |
| 22–29 | Polylogarithmic and fixed-epsilon claims agree with the later theorem statements. The implication from a fixed logarithmic power to every fixed positive epsilon is valid. Endpoint wording: RC-01. Conjecture-version attribution is an external source dependency. |
| 30–40 | Harmonic ceiling, leading coefficient, eventual threshold, asymptotic deficit, and priority wording were compared with the later harmonic theorem statements and obstruction family. No contradiction found in the abstract. Full harmonic proof audit belongs to its assigned reviewer. |
| 41–52 | Graph, degree, adjacency-rank, index, fractional matching, and ordinary matching definitions; edge counted once. Nonnegativity and the load constraints imply `0 <= z_e <= 1` and `nu <= F`. No finding. |
| 53–60 | Main theorem and scope of uniform sharpness. Empty graph is compatible with both inequalities. No finding. |
| 61–69 | Removal of isolates, nonempty `F >= 1`, upper bound `F <= n/2`, and extension of the stated classical order theorem to disconnected graphs. The component-square lower bound equals `n-k+k(k-1)`, which is at least `n-1`. Classical connected theorem taken as stated. |
| 70–79 | Degree-vector Rayleigh, reciprocal Cauchy, and Frobenius spectral bound. `x^T A x = 2S`, `x^T x = 2m`; hence `S <= m rho`. These prove the displayed spectral estimates directly. No connectedness or regularity assumption needed. |
| 80–95 | Optimal matching exists in a finite compact feasible polytope; `T > 0`, `T <= m`, disjoint-edge case `m = F`, and the complementary Cauchy split. Both denominators are positive when `m > F`; `m > 2F^2` gives the claimed strict bound. No finding. |
| 96–105 | Replacing `S` by its upper bound weakens the lower bound in the correct direction. The convex scalar function decreases up to `F sqrt(2m)`, which is at least `m` in this regime. The denominator `sqrt(2m)-1` is positive. No finding. |
| 106–110 | Small-mass order argument, concavity, and endpoint arithmetic. `5 > 3^{4/3}` follows from `125 > 81`. No finding beyond the explicit classical-input dependency. |
| 111–126 | Substitution into `B(F,m)`, monotonicity of `4/t-2/t^2`, rational upper bound, and expansion of the sum-of-squares identity. The expression is strictly positive for `u >= 0`; no computational approximation is required. No finding. |
| 127–137 | Principal-minor rank argument and cycle-based fractional matching. The characteristic-polynomial coefficient is nonzero up to its conventional sign; a nonzero determinant term gives the required cycles. Odd cycles retain weight one-half. Single-edge equality is correct. Attribution not externally authenticated. |
| 138–146 | `F^2 <= Rm`, weakening the two complementary denominators, and discarding the positive `F^2/(m sqrt(2m))` term. All directions are correct. No finding. |
| 147–156 | Scalar minimum at `m = 2 F^{4/3}` gives `3F^{2/3}/2`; solving the resulting quadratic in `sqrt(R)` yields the stated bound. The disjoint-edge case also satisfies it. No finding. |
| 157–165 | Sharp asymptotic theorem, absolute-constant meaning, and proof opening. No finding. |
| 166–173 | Original-degree partition, feasible retained matching, and weighted split. Mathematical meaning is consistent; explicit definitions recommended in RC-02. |
| 174–190 | Cross-inflation bound, its zero-cross-degree case, unused endpoint baseline with factor one-half, and `f/sqrt(B)` exception. Nonisolated degrees are at least one. No inequality defect found. |
| 191–201 | Cross-graph hub degrees, original-to-cross degree comparison, bipartite spectral bound, empty-cross case, and paid comparison. Hub-internal original contribution can be discarded because it is nonnegative. No matching is transferred. No finding. |
| 202–213 | Degree cutoff loss `2m/D`, AM–GM bound on `T`, internal touching-edge count counted once, original-index lower bound per such edge, and `T <= c/2 + tau`. No finding. |
| 214–228 | Exponents for `D`, `B`, retained mass, cross-count lower bound, multiplicative error, and hub-ratio gate. The stated single threshold implies every displayed inequality, including `delta <= 1/(1024 C^6)`. No finding. |
| 229–242 | Scalar minimization over positive cross volume, relative-error expansion on fixed positive intervals, fixing `C=3`, and bounded-range absorption. The coefficient and `3/5` exponent follow. No finding. |
| 243–256 | Even-parameter sharpness construction, perfect matching, degree formula for `R`, and leading ratio. The matching covers every vertex and proves `F = n/2`. Construction-priority wording is appropriately limited; attribution remains externally unverified. |
| 257–266 | Half-power theorem and its relation to the previous leading coefficient. No finding. |
| 267–291 | Endpoint exception, retained surplus formula, its lower bound, behavior at zero cross degree, and paid inequality before cross minimization. The surplus is obtained together with the exception, not by assuming all its terms are unused edge weights separately. No finding. |
| 292–305 | `S_0`, `W`, `Y`, completion scale, `2T <= W <= Y <= 3m`, and loaded-vertex Cauchy. Bare-sum domain is covered by RC-02. The stronger estimate `Y <= 2m` would also suffice but is unnecessary. |
| 306–317 | Square completion and scalar leading minimum. Since `f > 0`, `Y >= 2T > 0`; no positive-cross hypothesis is needed. No finding. |
| 318–334 | Nonnegative debts, exact `2T = Y-(J+Q_0)`, reciprocal expansion, and subtraction of the same scalar minimum. Coefficients of both debts are preserved. No finding. |
| 335–349 | Exact variance and imbalance identities; large-endpoint dichotomy; tail bound on weighted matching mass. For the low-product case, the square-root ratio is below one-quarter, giving imbalance greater than `9M/16 > M/2`. The final coefficient 12 follows from the simultaneous debt estimates. No finding. |
| 350–361 | Restriction to below-leading graphs, original edge-count estimate, degree range, hub ratio, and `A_0`, `kappa` bounds. All estimates are uniform over the given cutoff range. No finding. |
| 362–383 | Loaded cross-row count, unloaded incidences, all-hub lower cross degrees, and the `h=0` case. The negative unloaded term has the correct inequality direction. Every hub, including a wholly unloaded row, is counted. No finding. |
| 384–390 | Debt constant 11664, auxiliary index bound, and resulting hub-count constant 23328. Direct substitution gives the stated values. No finding. |
| 391–411 | Full lost mass, fractional-power product bound, feedback coefficient 69984, and half-power slack. Products with exponents at most one dominate the corresponding linear factors; the absorption coefficient is positive with the fixed `M_0`. No finding. |
| 412–425 | Actual-deficit rearrangement, retention of `-E_0`, and sign after substitution. This step does not mistake an upper slack estimate for a deficit bound. No finding. |
| 426–444 | Fixed schedule constants, moment and tail coefficient bounds, extra removed mass, and normalized recurrence. Both pre-normalization coefficients fit below `G_0`. No finding. |
| 445–454 | Restriction of one original optimum, initial loss, finite descending schedule, last intermediate interval, and unchanged original degrees. The initial threshold ensures at least one intermediate step. No finding. |
| 455–473 | Reverse geometric sums, appended term, finite forcing and amplification, and every-prefix loss. Numerical bounds are correct; specify the power base as in RC-04. |
| 474–480 | Chronological retained-mass induction and next-cutoff gate. Initialization and every subsequent step satisfy `f >= F/2` before the certificate is invoked. No finding. |
| 481–493 | Terminal error, bounded-mass extension, empty case, and `F_0 = 10^576`. Arithmetic and scope of the coarse threshold are correct. No finding. |
| 494–498 | Expansion of the sharpness deficit: `R = 3t^2/2 - t + 7/8 + O(1/t)` and `K_*F^{2/3} = 3t^2/2 + 1 + O(1/t^2)`. This excludes `o(F^{1/3})`; it does not prove necessity of logarithmic loss. No finding. |
| 499–509 | Four-ninths theorem and distinction between a structural witness and a fresh restricted matching. No finding. |
| 510–539 | All refined accounting definitions, zero-cross-degree conventions, exact inflation, exact full edge identity, and nonnegative remainders. I expanded the terms directly; their difference is the unused endpoint baseline minus exact cross inflation. The ordered `Xi` sum has the correct factor one-half. Bare-sum convention: RC-02. |
| 540–550 | Exact reciprocal-variance identity, low-degree edge-product bound, and complete endpoint exception payment. Only positive-weight edges matter, and their other endpoint has original degree at most `D`. Counting each edge once includes both endpoint shares. No finding. |
| 551–565 | High-degree/small-cross case, remaining cross payment, internal-degree split, and additive exception constants. Restrict the quotient explicitly to positive-load vertices as in RC-03. With that intended domain, each bound is valid, and the surplus coefficient is reduced once. |
| 566–579 | Singular-value and reciprocal-Cauchy cross estimate, paired hub allowance, its positive-part clipping, and surplus completion. Original hub degree sums are `c+2e_H`; cross column degree sums are `c`. The displayed payment follows. No finding. |
| 580–588 | Full-leading slack, coefficients of reciprocal variance and the two debts, and retained leading coefficient one. No second payment of surplus or hub-internal edges was identified. No finding. |
| 589–606 | Half-power witness, actual debt/hub/surplus bounds, old cross-volume lower bound, and fixed-before-restart quantifiers. Retaining half the surplus gives `E_0 >= Z_0/2 - 2 kappa^2 sqrt(D_w B_0)`, proving the claimed surplus bound. The `S_0` exponent is strictly smaller than `4/3`. No finding. |
| 607–618 | Choice of a fixed `T_0`, old/new threshold order, distinct old-surplus charge for each newly admitted hub, and resulting all-hub count. `q_{0,v} > d_v/2` follows from `d_v > B >= 2h_0`. No finding. |
| 619–628 | Old loaded cross-incidence preservation, lower bound on new cross volume, paired allowance exponent, and prohibition on importing old matching mass. The witness is used only for graph parameters. No finding. |
| 629–638 | Fresh optimum and degree range, lower moment bound, `r_*`, `eta`, and positive remaining coefficients, uniformly for every admitted cutoff. No finding. |
| 639–653 | Exception exponents, completion and allowance costs, total-loss slack, and transfer of the moment tail. Both exception terms are at most a fixed multiple of `F^{4/9} sqrt(s)` on this range. No finding. |
| 654–673 | Fresh initial restriction, normalized recurrence, fixed constants, finite schedule, every-prefix mass induction, and accounting of all prior loss. The old witness's mass is absent from this recurrence. No finding. |
| 674–685 | Exact final-deficit rearrangement and terminal constant, bounded-range absorption, and empty case. All thresholds are finite and chosen independently of the individual graph. No finding. |
| 686–688 | Blank separator and non-rendered placement comment for the following lemma. No mathematical issue; removal of stale editorial source comments is optional and not a required correction. |

## Key independent calculations retained for replay

1. For the refined ledger, use `1-alpha_v = q_v/(sqrt(d_v)+sqrt(c_v))^2`. Then `Z_v-epsilon_v+G_v` equals `[(q_v-ell_v)/sqrt(B)-q_v alpha_v lambda_v]/(2sqrt(d_v))`. Adding `Xi` restores the exact original unused weights, while the second term is precisely the modified-cross inflation.
2. For the moment tail, the debt inequality gives `J <= E_0 Y^2/(2A_0 f^2)` and `g <= E_0/A_0`. Since `T <= Y/2`, multiplying their sum by `16/M` gives `12 E_0 Y^2/(A_0 f^2 M)`. This uses the same retained matching and original degrees throughout.
3. For the old actual surplus, `R >= scalar_minimum + Z_0/2 - 4kappa^2 L_0`; hence the definition of `E_0` yields `Z_0 <= 2E_0+4kappa^2L_0`. This verifies the structural witness's actual surplus, rather than merely an upper bound on a discarded correction.
4. For the fresh four-ninths schedule, the original matching loss starts at `36F^{7/9}`. After normalization the forcing is `sqrt(s)/s_next` and the amplification increment is a fixed multiple of `1/s_next`. The finite geometric bounds control every prefix before the next retained-mass assumption is used.

## Handoff limits

This report is complete for the assigned source range. RC-01 through RC-04 are proposed comments, not implemented changes. The lead owns acceptance, edits, integration with the other reviewers, compilation/rendering, and public delivery. External bibliographic verification, the complete later polylogarithmic/harmonic proofs, executable source review, and rendered-page inspection are not claimed as completed by this reviewer.
