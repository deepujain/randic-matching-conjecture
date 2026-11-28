# Overnight checkpoint 20: a universal four-ninths Randić remainder

28 November 2026 UTC. The accepted universal Randić remainder improves from one-half to four-ninths:

    R >= [3/2^(1/3)] F^(2/3) - C F^(4/9)

for every finite simple graph, with one absolute constantC. The leading coefficient remains sharp. The known necessary correction scale isF^(1/3); its universal sufficiency remains open. Historical priority and external expert acceptance are unconfirmed.

The seventeen-page manuscript/PDF now contains the complete proof. The earlier half-power proof remains as an intermediate result that constructs the needed structural witness. This is the same active overnight campaign, with search stopping by16:00UTC and final integration beginning by15:30UTC.

## The new payment changes the old barrier

The [actual-neighbor identity](overnight-randic-matching-exception-frontier.md) preserved the original positive unused surplusZ while reducing the exception. The new [aggregate payment](overnight-randic-reciprocal-moments.md), with [first](overnight-randic-reciprocal-moments-review.md) and [second](overnight-randic-reciprocal-moments-second-review.md) independent audits, makes that improvement usable uniformly. With g the exact matching Cauchy gap, eta=sqrt(D/B), tau its matching mean degree-product root and r=tau^2/(8D), it proves

    epsilon <=4eta*g+epsilon_*+rho*Z,
    epsilon_* =R_cross/(2r)+fQ/[sqrt(B)r^(3/2)],
    rho=8/r+1/Q.

The proof partitions actual loaded endpoints. Low original degrees cost a portion of the exact Cauchy gap; high original degree with few hub neighbors costs a stated surplus fraction; sufficiently many hub neighbors are paid by actual original cross weights. The high/low internal-degree split completes the estimate. All zero-load and zero-cross cases are explicit, and bad edges are counted once with both endpoint shares included.

Crucially, the available surplus is reduced to(1-rho)Z. The resulting square-completion cost is2sqrt(DB)/(1-rho), not the old cost with a free second copy ofZ. Meanwhile U-4eta*g=f^2/T+(1-4eta)g retains coefficient one on the scalar leading term. Original hub-internal credit is paid once throughP=(e(H)/sqrt(c)-R_HH)_+.

Thus the adjusted slack retains simultaneous matching and degree debts without the previous relative leading-factor loss. This changes the accounting that caused the earlier independent matching-exception times surplus half-power barrier. It does not contradict that valid limitation of the older separate allowances.

## An old graph witness and a fresh matching schedule

The [finite continuation](overnight-randic-additive-tail-schedule.md), with [first](overnight-randic-additive-tail-schedule-review.md) and [second](overnight-randic-additive-tail-schedule-second-review.md) independent audits, supplies every retained matching and counts all original loss.

First, the accepted half-power schedule supplies a fixed old witness atB0 proportional toF^(2/3). Its actual unused surplus and hub count areO(F^(1/2)); unloaded cross volume isO(F^(7/6)); cross volume is at leastF^(4/3)/12. The new thresholdB proportional toF^(5/9) is fixed using this witness. Distinct old-surplus vertex terms count every newly admitted hub. Old loaded incidences, which remain on the nonhub side, preserve a positive new cross count even though individual old cross edges may become hub-internal. This gives the original paired allowanceP=O(F^(4/9)). The old surplus only bounds a graph parameter; it is not spent again in the new partition.

The old witness's lossO(F^(5/6)) would be too large for the new theorem. Instead start a separate restriction of an original optimum directly atD0=F^(5/9), losing at most36F^(7/9). The graph partition remains fixed throughout this new schedule. Uniformly atD=F^(1/3)s with1<=s<=F^(2/9), Q=4 gives positive available surplus and a Cauchy-gap coefficient at least one-half. All new additive costs are bounded by a fixed constant timesF^(4/9)sqrt(s).

The exact weighted tail bound applies to the new slack, not to an obsolete gap coefficient. For all cumulative original lossell it yields the normalized recurrence

    L_next <=(1+G/s_next)L+G sqrt(s)/s_next,
    L=ell/F^(7/9).

A finite two-thirds-power schedule, ending at one fixed multiplier, has uniformly bounded forcing and amplification. Every valid prefix loses less than117F^(7/9), closing the retained-mass bootstrap before each later application. No lost mass is restored and no limit is taken inside constants indexed by stage count.

At the terminal cutoff, the exact slack is rearranged with its negative slack term retained until nonnegativity is established. The original matching-loss contribution and all payments areO(F^(4/9)), giving the actual deficit bound. One absolute coefficient covers the remaining bounded interval ofF usingR>=0. The explicit sufficient constants and thresholds are enormous existence estimates, with no practical numerical claim.

## Complete paper integration and independent review

The paper derives the old witness bounds inside its body from its preceding half-power proof, including an upper bound for the actual old surplus and a positive cross-volume bound. The new proof contains the exact unused-edge identity, endpoint partition, stated surplus expenditure, full-leading debt, graph partition, fresh initialization, finite schedule and all-mass extension. It does not merely refer to an internal research note for the new theorem. Its abstract states the same four-ninths error.

The final manuscript has [two](overnight-manuscript-four-ninths-review.md) [integration audits](overnight-manuscript-four-ninths-second-review.md). One integration/schedule reviewer authored the reciprocal lemma; that review is not counted as independent certification of that lemma. The other reviewer independently audited the reciprocal input and complete new continuation. A separate second base-input audit, by the schedule author rather than the reciprocal-source author, also reconstructs that lemma from its endpoint definitions; it is not counted as an independent audit of its own schedule application. That reviewer earlier authored an old half-power schedule; the inherited old source already has two separate independent audits, and the present reviews are not counted as fresh audits of that older source. These distinctions preserve the actual dependency and authorship record. The lead read the complete new sources and reviews and independently reconstructed their finite accounting.

Final manuscript SHA-256:

    003bdd9ed986f1773a1b1ec7ab706af45b37ac117e675413f0c8c5fd90d490f4

Final PDF SHA-256:

    4ed0a82e9d7c418b0f9812e0fff9829ab3b53e22f57d8020f3190495680eb08c

The PDF has17pages and161427bytes. Native editor compilation and warning-free Tectonic export passed. A standard missing font required an authorized network fetch by the existing exporter; one initial1.67pt overfull paragraph was moved to a display. Local auxiliary r and surplus fraction rho were renamed r_* and omega to avoid collisions with adjacency rank and spectral radius. Both final-hash audits check those changes. Every rendered page was visually inspected; no clipping or unreadable formula was observed.

The README was condensed around current results and review links instead of retaining a long sequence of superseded claims. The visualization now displays the four-ninths result and links to the paper. Existing browser checks passed for all three exact witnesses, every drawn vertex/edge count, switching and mobile overflow; the refreshed screenshot was inspected. No numerical theorem is inferred from those interface checks. The harmonic proof and finite threshold7,777,636 are unchanged.

## Exact source receipts and execution limits

- Reciprocal source:724c2eb6df585a65b4a6e4c9de71ee9de32bfb4714b651907516faa1885dc430; first audit:8b9ebc27e4a3161030e65fdeebbabd910ea4bc3a38231cb29f14f2a33453c8af; second:7eeaf123fd7cbbf7ec02fda9dbbd93c4de9052392a0238f569baa85594eb0209.
- Schedule source:104502dc5417c59d2ee18c5314a4b3e8999ff184a977bba01c04b6e10f4f7a12; first audit:7fa3773e0907bb05a46db1a69f395fea7ce5b528754dd935273a0dd41c040167; second audit:366a508154ff89996b538aa9404169728aa7c0ff6001b650e82eab3c73bda3ed.
- First manuscript audit:14bcaccf7afbf87bea48a58bd02a2660df43f309c527cae8e67ce3d6a6ad9899; second:c3c081eafd4fe74f6632fa0511353d8f81d481b7567f33b85bd02d9eb94073d2.

No numerical search or reservation was added. Seeds are inapplicable to the symbolic proof. Numerical accounting remains2.879625 measured seconds plus108 conservatively charged seconds. Actual agent and process inspection preceded reuse of existing roles; no owned numerical search was found. Model settings were inherited without overrides; unavailable provider/model identity is not inferred from role names. Commands, failed export/browser sandbox attempts and successful recovery are retained in the lead's execution receipt. Compilation, rendering, hashing and interface checks are not numerical graph-search time.

Newly delivered hub-count and residual harmonic notes remain separate supporting branches and are not used to strengthen this theorem. The second reciprocal-input audit passed; a bounded new-source priority comparison is assigned; exploration below the current hub scale continues under explicit accounting limits. No query result is presumed before its report arrives. Publication priority, universal one-third correction and the finite all-mass harmonic31/8 statement remain unresolved. These are correlated internal agent checks, not human refereeing or proof-assistant verification. No award, novelty certification, submission or contact is claimed.
