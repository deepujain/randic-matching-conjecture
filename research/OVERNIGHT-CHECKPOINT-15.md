# Overnight checkpoint 15: uniform endpoint and sparse-core correction

28 November 2026 UTC. This checkpoint replaces the paper's epsilon remainder by the exact endpoint exponent 8/15 and publishes a separate finite one-third correction theorem for a specified family. The same overnight campaign remains active.

## Uniform endpoint, fully integrated

The [endpoint source](overnight-randic-endpoint-remainder.md), with [first](overnight-randic-endpoint-remainder-review.md) and [second](overnight-randic-endpoint-remainder-second-review.md) independent audits, proves

    R >= [3/2^(1/3)] F^(2/3) - C F^(8/15)

with an absolute constant C. The lead read the source and both audits and checked the original-degree finite certificate, tail coefficients and cumulative-loss recurrence. The new proof uses a finite square-root cutoff schedule, with both forcing sums and multiplicative amplification bounded independently of its length. Every prefix preserves more than half the original matching mass, closing the bootstrap. The last cutoff is an explicit constant multiple of F^(1/3). All original losses are counted. No limit is taken inside fixed-stage implicit constants.

The explicit proof constants are extremely coarse: G=10^8, A=G^5, sufficient large-mass threshold F>=A^15=10^600, cumulative loss below117F^(13/15), and endpoint error coefficient351+113A^(2/5) on that range. Adding3A^2 covers smaller positive masses. These are symbolic existence bounds, not practical thresholds or numerical optimization results. The known necessary correction remains orderF^(1/3); its universal sufficiency is not proved.

The final thirteen-page manuscript and PDF contain the complete endpoint proof, replacing the superseded fixed-stage proof after the quantitative tail lemma. The abstract and theorem state an absolute endpoint constant. Independent integration audits [one](overnight-manuscript-endpoint-review.md) and [two](overnight-manuscript-endpoint-second-review.md) bind the final source. The harmonic proof and its finite threshold7,777,636 are unchanged.

Final manuscript SHA-256: a4e4f8147962862060de828e00f129e034583d479fa551b809efc26073a6f5a8.

## A stronger correction in a precise family

The [average-degree core theorem](overnight-randic-core-correction.md), with [independent audit](overnight-randic-core-correction-review.md), proves the following finite bound. Let a fractional-perfect core C on n vertices have average internal degree q. Join it completely to any graph on b hubs, where1<=b<=n, and write N=n+b. Then F=N/2 exactly and

    R >= (3/2)N^(2/3) - q N^(1/3)
                         - q^2/2 -27(q+1)^(3/2) -1/2.

For each fixed bound q<=Q this is an orderF^(1/3) correction, even for nonregular cores with unbounded maximum degree. The same average degree controls both the core's fractional-matching Cauchy denominator and the cross-edge Jensen bound. A finite square completion retains the coefficientq on N^(1/3). The known matching-core example shows that coefficient one is sharp when q=1. Optimality for largerq, growing-average cores, incomplete joins, satellites and arbitrary graphs are not asserted. This theorem remains a supplement, not an extra theorem in the current PDF. The lead reconstructed the exact matching, reciprocal inequalities, scalar identity and all finite regimes.

## Reviewed limits of the current proof method

The [hub-volume alternative](overnight-randic-hub-loss-frontier.md), with [audit](overnight-randic-hub-loss-frontier-review.md), retains original hub-hub contributions and gives a finite volume-sensitive certificate without requiring h/B<1. Hub-hub edges cannot pay the entire cross-normalization loss: a matched complete-bipartite sharp family with clique hubs has deficit tending to1/2, and a finite t=2 radical comparison certifies failure exactly. This alternative alone does not improve the universal exponent.

The [endpoint barrier analysis](overnight-randic-endpoint-barrier.md), with [audit](overnight-randic-endpoint-barrier-review.md), keeps the exact square root and shows that the projected surplus still permits a loss asymptotic to one-half times its volume scale, even with zero Cauchy and AM-GM matching debts. This is a synthetic scalar tuple, not a graph realization. An actual sharp family separately forbids an almost-full matching restricted below the natural F^(1/3) degree scale. Finally the exact identity

    (F^2/B^2) (sqrt(DB))^4 = D^2 F^2

bounds the best result of optimizing those two separate error envelopes at the natural cutoff, without assuming power-law choices. It is a barrier to this accounting method, not a graph-theoretic lower obstruction at8/15. A joint incidence estimate may bypass it.

## Sources, execution and validation

Accepted source hashes:

- Endpoint:93338550c5f69dcabc70ab5dbb3cc2f96564c875ea06e7804b088976f77f5cf4.
- Core correction:470f1875bcbe2b24eff1acd0d06b0b2f666cdd4b757ea6db000b6ecead765f22.
- Hub volume:d5ecd9fae626f444a01fec33d4682d29a933f3a06026161a263405a23cd0ef39.
- Endpoint barrier:04f5dc8dd3183045ee8063df32b3c239c69d1ff6e300ea51abab0d2520f690c8.

Actual agent and process inspection found three completed roles and no owned numerical searches. The existing roles were reused within the cap, with separate report paths and lead-only core editing/publication. Symbolic deductions used no seeds, searches or literature queries. Numerical accounting remains2.879625 measured seconds plus108 conservatively charged seconds, no active reservations. Role names do not establish provider/model identity; no override was requested or made.

Native compilation and warning-free Tectonic export passed. Every rendered PDF page was inspected; the final bibliography layout was checked again after removing a redundant page break. The Chrome witness-value, drawn-count, switch and mobile tests passed, and the refreshed screenshot was inspected. Hash, JSON, local artifact links, privacy and whitespace checks accompany publication. Earlier checkpoint14 Pages deployment succeeded; checkpoint15 publication/deployment is verified separately.

The exploration branch investigates controlled harmonic compression, with exact obstructions kept distinct from universal graph counterexamples. A cover-rigidity note is pending independent review. No historical novelty, award, external human review, proof-assistant verification, paid compute, contacts or submission is claimed. The all-mass finite harmonic conjecture and universal one-third Randić correction remain open. Search deadline remains16:00UTC; final integration begins by15:30UTC.
